import json
import socket
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from urllib.request import urlopen

from websockets.sync.client import connect


def free_port():
    with socket.socket() as server:
        server.bind(("127.0.0.1", 0))
        return server.getsockname()[1]


def wait_for(action, timeout=25):
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        try:
            result = action()
            if result:
                return result
        except OSError:
            pass
        time.sleep(0.25)
    raise RuntimeError(f"Timed out waiting for {action}")


def main():
    base = Path.cwd()
    chrome = Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe")
    app_port, debug_port = free_port(), free_port()
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp, (Path(tmp) / "server.log").open("w") as log:
        profile = Path(tmp) / "browser-profile"
        downloads = Path(tmp) / "downloads"
        downloads.mkdir()
        server = subprocess.Popen(
            [sys.executable, "-m", "streamlit", "run", "app/streamlit_app.py", "--server.headless=true",
             "--server.address=127.0.0.1", f"--server.port={app_port}", "--browser.gatherUsageStats=false"],
            cwd=base, stdout=log, stderr=log, creationflags=subprocess.CREATE_NO_WINDOW,
        )
        browser = None
        try:
            url = f"http://127.0.0.1:{app_port}"
            wait_for(lambda: urlopen(url + "/_stcore/health", timeout=2).read() == b"ok")
            browser = subprocess.Popen(
                [str(chrome), "--headless=new", "--no-first-run", "--disable-background-networking",
                 "--no-default-browser-check", f"--remote-debugging-port={debug_port}",
                 f"--user-data-dir={profile}", "about:blank"],
                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, creationflags=subprocess.CREATE_NO_WINDOW,
            )
            def target():
                with urlopen(f"http://127.0.0.1:{debug_port}/json/list", timeout=2) as response:
                    return next((item["webSocketDebuggerUrl"] for item in json.load(response)
                                 if item["type"] == "page"), None)

            with connect(wait_for(target), open_timeout=10) as ws:
                counter = 0

                def call(method, **params):
                    nonlocal counter
                    counter += 1
                    ws.send(json.dumps({"id": counter, "method": method, "params": params}))
                    while True:
                        response = json.loads(ws.recv(timeout=15))
                        if response.get("id") != counter:
                            continue
                        if "error" in response:
                            raise RuntimeError(response["error"])
                        return response["result"]

                def read(expression):
                    result = call("Runtime.evaluate", expression=expression, returnByValue=True)
                    if "exceptionDetails" in result:
                        raise RuntimeError(result["exceptionDetails"])
                    return result["result"].get("value")

                def click_label(label, scope="document"):
                    expression = (
                        f"Array.from({scope}.querySelectorAll('label,button'))"
                        f".find(el=> el.textContent.trim() === {json.dumps(label)})"
                    )
                    return read(f"(()=>{{ const node={expression}; if(!node) return false; node.click(); return true; }})()")

                call("Page.enable")
                call("Browser.setDownloadBehavior", behavior="allow", downloadPath=str(downloads))
                pages = {
                    "Overview": "Latest available prices", "Trends": "Historical price trends",
                    "Market Comparison": "Compare market prices", "Forecast": "Historical price forecasts",
                    "Alerts": "Historical alerts", "Inflation Link": "Food prices and inflation",
                }
                for width, height, mobile in ((1366, 900, False), (390, 844, True)):
                    call("Emulation.setDeviceMetricsOverride", width=width, height=height,
                         deviceScaleFactor=1, mobile=mobile)
                    call("Emulation.setTouchEmulationEnabled", enabled=mobile)
                    navigation = call("Page.navigate", url=url)
                    print(f"Navigation {width}: {navigation}", flush=True)
                    try:
                        wait_for(lambda: read("document.body && (document.body.innerText.includes('Latest available prices') || document.body.innerText.includes('could not read the saved results'))"), timeout=35)
                        assert read("document.body.innerText.includes('Latest available prices')"), read("document.body.innerText")
                    except (RuntimeError, AssertionError):
                        print(read("({title: document.title, url: location.href, body: document.body && document.body.innerText.slice(0,1500)})"), flush=True)
                        print((Path(tmp) / "server.log").read_text(errors="replace"), flush=True)
                        raise
                    state = read("({width:window.innerWidth, screen:screen.width})")
                    assert state["width"] == width, state
                    for page, heading in pages.items():
                        sidebar = "document.querySelector('[data-testid=stSidebar]')"
                        wait_for(lambda: click_label(page, sidebar))
                        wait_for(lambda: read(f"document.body.innerText.includes({json.dumps(heading)})"))
                        assert not read("Boolean(document.querySelector('[data-testid=stException]'))"), page
                        print(f"{width}px: {page} passed", flush=True)
                    if not mobile:
                        wait_for(lambda: click_label("Overview", sidebar))
                        wait_for(lambda: click_label("Download latest prices"))
                        wait_for(lambda: (downloads / "latest-prices.csv").is_file())
                        assert "price_per_kg_ghs" in (downloads / "latest-prices.csv").read_text(encoding="utf-8")
                        print("Browser CSV download passed", flush=True)
        finally:
            if browser is not None:
                browser.terminate()
                browser.wait(timeout=15)
            server.terminate()
            server.wait(timeout=15)


if __name__ == "__main__":
    main()
