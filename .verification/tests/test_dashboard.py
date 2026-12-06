from pathlib import Path

from streamlit.testing.v1 import AppTest


APP = Path(__file__).resolve().parents[1] / "app" / "streamlit_app.py"


def test_dashboard_pages_and_empty_selection():
    app = AppTest.from_file(str(APP), default_timeout=40).run()
    for page, section in {
        "Overview": "Latest available prices",
        "Trends": "Historical price trends",
        "Market Comparison": "Compare market prices",
        "Forecast": "Historical price forecasts",
        "Alerts": "Historical alerts",
        "Inflation Link": "Food prices and inflation",
    }.items():
        app.sidebar.radio[0].set_value(page).run()
        assert not app.exception, page
        assert section in [heading.value for heading in app.subheader]
        assert app.get("download_button"), page
    app.sidebar.radio[0].set_value("Forecast").run()
    app.sidebar.multiselect[1].set_value(["Beans"]).run()
    assert "There are no trained rice or yam models" in app.info[0].value
    app.sidebar.multiselect[0].set_value([]).run()
    assert "There are no prices" in app.info[0].value
