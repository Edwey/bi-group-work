the Earnings Vault and that even a good name  for the feature and i agree with you on A it provides flexibility  and makes usability easier
Excellent. That gives us a much stronger system.

I'm adding both decisions to the product blueprint.

1. Competition and administrative roles
Confirmed requirement
Every role is allowed to compete and earn money. Having administrative responsibilities must never disqualify someone from participating in the competition.

Role

Can compete?

Can review submissions?

Owner

Yes

Yes, except own submissions

Administrator

Yes

Yes, except own submissions

Moderator

Yes

Yes, except own submissions

Member

Yes

Only if granted review permission

There will be a strict rule:

Nobody can approve, reject or verify their own earning submission.

Even when someone is the group owner, their submission must go through another eligible reviewer.

We'll also implement:

Reviewer identity and timestamps.

A complete verification history.

Reasons for rejection.

Dispute and appeal functionality.

Protection against unauthorized changes to approved records.

Audit logs for administrative actions.

One important technical detail: roles and competition participation will be separate permissions. This means the system won't accidentally prevent an administrator from appearing on the leaderboard.

2. The Earnings Vault
Confirmed feature
I suggest we retain the name Earnings Vault.

The Earnings Vault will be a user's central financial activity record, independent of their group memberships.

Its responsibilities will include:

Recording personal earnings.

Attaching supporting evidence.

Categorising income sources.

Tracking verification status.

Selecting which groups receive a submission.

Keeping a history of submitted, approved, rejected and disputed earnings.

Preventing accidental duplicate submissions within a group.

An earning submitted to multiple groups will have one underlying financial record but separate group-specific submission and verification records.

This distinction will be important when designing our database.

3. Next decision: What exactly counts as money made?
This is a very important decision because it determines the leaderboard rankings.

Consider these examples:

Activity

Money received

Expenses

Actual profit

Freelance design

GH₵500

GH₵50

GH₵450

Selling clothes

GH₵1,000

GH₵700

GH₵300

Website development

GH₵2,000

GH₵200

GH₵1,800

Salary

GH₵3,000

—

GH₵0 eligible

I see three possible approaches:

How should the leaderboard calculate earnings?


Gross income

Count the entire amount received before expenses.


Net profit (my recommendation)

Count money received after deducting direct business expenses and refunds.


Track both

Display gross income and expenses separately, but decide which figure determines the winner later.

My recommendation is net profit. Otherwise, someone selling GH₵10,000 worth of products after spending GH₵9,500 could defeat someone who genuinely earned GH₵2,000 from freelancing.

We need the competition to reward actual additional wealth generated, not simply money passing through someone's hands.

Our earnings measurement preference is: net. Continue defining the income rules.
Excellent. Net profit will determine the official leaderboard rankings.

This is an important decision because we want to reward the money someone has genuinely generated, not simply the amount of money that has entered their bank account.

1. Proposed official earnings calculation
NET EARNINGS FORMULA

Revenue − Expenses
Money received

GH₵1,000

Cost of products/materials

− GH₵300

Delivery expenses

− GH₵50

Payment processing fees

− GH₵20

Eligible net earnings

GH₵630
Proposed calculation rules
Only money actually received counts, not promises or unpaid invoices.

Direct expenses related to generating that income must be deducted.

Refunds and chargebacks must be deducted.

Payment processing and marketplace fees must be deducted.

Borrowed money and money transferred between personal accounts are not income.

Expenses must have supporting evidence where applicable.

One earning must not be counted twice in the same group.

For the first version, I recommend deducting direct expenses rather than general personal expenses such as rent, food and electricity.

2. What counts as eligible income?
Here is my proposed classification.

Proposed eligible sources
Income source

Example

Freelancing

Graphic design, programming, writing

Online business

Selling products online

Physical business

Clothing, food, accessories

Digital products

Templates, ebooks, software

Content creation

YouTube monetisation

Affiliate marketing

Referral commissions

Independent services

Photography, repairs, tutoring

Gig economy

Independent delivery or service work

Contract work

Independently sourced projects

Royalties

Income from licensed work

Excluded income
Income source

Reason

Salary

Regular employment income

Overtime

Employment-related

Employment bonuses

Employment-related

Allowances

Not independently generated

Gifts

Not earned

Pocket money

Not earned

Loans

Money that must be repaid

Personal transfers

Not new income

Reimbursements

Repayment of expenses

Selling personal belongings

Liquidating existing possessions

There are also some borderline categories we need to settle.

3. Important edge cases
Consider these situations:

You invest GH₵500 and eventually receive GH₵800. Is the GH₵300 profit eligible?

You win GH₵1,000 in a competition. Does that count?

You sell something you already owned for GH₵2,000. Is that eligible?

You receive rental income from a property. Does that count?

You make money from cryptocurrency or stock trading. Does that qualify?

I don't want to silently make these decisions because they could significantly affect the competition.

4. Let's settle investment and passive income
Should investment and passive income count towards the leaderboard?


Yes, include them.

Investment profits, rental income, dividends, royalties and similar income can count, provided they are genuine and verifiable.


Only actively generated income.

Freelancing, business, independent services and similar activities count. Passive investment returns do not.


Allow selected categories.

We establish exactly which investment and passive income types qualify.

Any additional thoughts? (Optional)

1. Yes it is an investment so it counts
2. yes its a competition so you worked for it 
3. yes it is business just because its yours doesnt stop it from being business
4. if uou had any way or form in the rental the yes it counntgs because i can rent my house nd get paid is income and making money
5. yes it counts as long as the money isnt from what we previously stated before then it should count with good reason
My recommendation: Allow selected categories. I don't think we should automatically disqualify someone who generates genuine income through investments, but we must distinguish actual realised profits from deposits, borrowed capital and changes in asset value.

Once we settle this, we'll define the evidence requirements, verification workflow and anti-cheating protections. These three areas will form the foundation of the Earnings Vault.

Investment and passive income policy: all. Additional thoughts: 1. Yes it is an investment so it counts
2. yes its a competition so you worked for it 
3. yes it is business just because its yours doesnt stop it from being business
4. if uou had any way or form in the rental the yes it counntgs because i can rent my house nd get paid is income and making money
5. yes it counts as long as the money isnt from what we previously stated before then it should count with good reason. Continue defining the official income rules.
Now I understand your thinking much better. You're not trying to restrict people to traditional side hustles. You're trying to recognise any legitimate way a person can independently generate additional income.

That is a much better foundation for this application.

I'm updating the income policy accordingly.

1. Official income eligibility policy
Approved direction

The application will recognise the following income categories.

Category

Examples

Eligibility

Freelancing

Design, programming, writing

Eligible

Business

Retail, food, clothing

Eligible

Digital income

YouTube, ebooks, software

Eligible

Investments

Stocks, cryptocurrency

Eligible

Passive income

Dividends, interest

Eligible

Rental income

Property, equipment, vehicles

Eligible

Asset sales

Selling personal belongings or property

Eligible

Competition prizes

Hackathons, tournaments, competitions

Eligible

Affiliate income

Referral commissions

Eligible

Royalties

Licensing, intellectual property

Eligible

Independent contracts

Projects and consulting

Eligible

We'll also have an Other Income category for legitimate income sources that don't fit the predefined categories.

A user must explain the source, and the submission goes through normal verification.

2. The official exclusions
These remain ineligible regardless of the competition:

Regular salaries and wages.

Overtime and employment-related bonuses.

Employment allowances.

Gifts and pocket money.

Loans and borrowed money.

Transfers between personal accounts.

Reimbursements.

Promised payments that haven't been received.

Your clarification also changes one of our earlier proposals:

Selling an asset you already own is now eligible. We won't automatically disqualify it because it wasn't purchased specifically for resale.

3. How we'll calculate different types of earnings
Net profit remains our official measurement, but different income sources require slightly different calculations.

Income type

Proposed calculation

Freelancing

Payment received − direct expenses

Retail business

Sales − stock costs − operating costs directly related to sales

Stock trading

Realised gains − losses − trading fees

Cryptocurrency

Realised gains − losses − transaction fees

Dividends

Dividends actually received

Rental

Rent received − eligible direct rental expenses

Competition prizes

Prize money actually received

Affiliate income

Commission received − direct earning costs

Asset sales

Sale proceeds − applicable acquisition cost − selling expenses

Two important safeguards:

Investment capital is not profit. Depositing GH₵1,000 into a trading account isn't an earning. Only realised gains count.

Unrealised gains aren't earnings. A cryptocurrency portfolio increasing in value doesn't count until the gain is realised.

This prevents people from inflating their rankings with money they haven't actually generated.

4. Evidence requirements
I propose that every earning has two components:

Financial evidence showing that money was received.

Source evidence explaining why the person received it.

For example, someone earning GH₵800 from website development could submit:

Client payment confirmation.

Invoice or transaction receipt.

Description of the completed website.

Direct expenses, if applicable.

Evidence should be private by default. Reviewers get access to the documents needed for verification, while other group members only see the approved earning information unless the submitter chooses to share more.

We'll also support redaction of sensitive information, such as bank account numbers.

5. Proposed submission workflow
Record income

User records the income in their Earnings Vault.

Provide supporting information

Select income category, describe the activity, enter amounts and upload evidence.

Calculate net earnings

The system calculates eligible net income after the applicable expenses and deductions.

Select competition groups

The user chooses which groups should receive the submission.

Review and verification

Eligible reviewers examine the submission. Nobody can review their own submission.

Approval or rejection

The system records the decision, reviewer, date and reasoning.

Leaderboard update

Approved earnings update the relevant competition leaderboard.

The submission statuses will be:

Draft
Pending review
Approved
Rejected
Disputed
Withdrawn
6. Four remaining income-rule decisions
Before finalising the official rulebook, I want to settle these edge cases.

1. Selling personal assets

Suppose you bought a phone for GH₵3,000 and later sell it for GH₵2,000. How should the system count this?


Only the net gain or loss after acquisition cost.

Count the full GH₵2,000 received.

Allow the group to decide based on the circumstances.
2. Competition winnings


Skill-based competitions and tournaments count.

All competitions, including random prize draws, count.

Competition winnings do not count.
3. Gambling and betting winnings


Exclude gambling and betting winnings.

Allow them, provided the actual net profit is proven.
4. Inheritance


Exclude inheritance because it wasn't independently earned.

Include it.

Inheritance itself doesn't count, but income subsequently generated from inherited assets does.
Once these are settled, we'll move into the detailed evidence-verification system, including duplicate detection, reviewer permissions, fraud prevention and appeals.

We're building something that should be fair even when the competition becomes much bigger than the original two-friend challenge.

Income rule decisions: Asset sales: review. Competition winnings: all. Gambling: net. Inheritance: sale. Continue planning.
Great. We've now established a fairly broad income policy. I particularly like that we're allowing different ways of making money rather than designing the competition around just freelancing and small businesses.

1. Official income rules — updated
Confirmed decisions
Income type

Final rule

Employment salary and allowances

Excluded

Freelancing and independent services

Eligible

Business income

Eligible

Investment profits

Eligible

Dividends and interest

Eligible

Rental income

Eligible

Asset sales

Case-by-case review

Competition winnings

All types eligible

Gambling and betting

Eligible on a net-profit basis

Inheritance

Transfer itself excluded

Income generated from inherited assets

Eligible

Gifts

Excluded

Loans

Excluded

Personal transfers

Excluded

Reimbursements

Excluded

There are a few safeguards I want to build into these rules.

Gambling: A GH₵1,000 withdrawal from a betting account isn't automatically GH₵1,000 of earnings. We need to calculate actual realised winnings after stakes, losses and fees over the relevant period.

Investments: Deposits and unrealised gains cannot count as earnings.

Asset sales: These go to manual review, where acquisition costs, sale value and the nature of the transaction can be considered.

Inheritance: Receiving inherited money or property doesn't count. Income subsequently generated from inherited property or investments can count. Selling an inherited asset will also require case-by-case review.

2. The Earnings Vault: Evidence and verification system
Now we're getting into one of the most important parts of the application.

I want the Earnings Vault to feel like a proper financial record system, not simply a form where people enter numbers.

Proposed evidence architecture
Every earning submission should contain three possible evidence components.

A. Proof of payment

Evidence that money actually reached the user.

Examples: Mobile Money transaction, bank transaction, payment gateway receipt, investment statement or signed cash receipt.

Required
B. Proof of income source

Evidence showing why the money was received.

Examples: Client invoice, completed project, sales record, rental agreement, competition result or dividend statement.

Required
C. Proof of expenses

Evidence supporting deductions used to calculate net profit.

Examples: Purchase receipts, delivery costs, platform fees and transaction charges.

Required when deductions are claimed
For cases where one document proves multiple things, we shouldn't force users to upload the same document twice.

We'll allow:

Images and screenshots.

PDF documents.

Receipts and invoices.

Multiple attachments per submission.

Explanations accompanying evidence.

Redaction of sensitive information.

Evidence will be stored privately. Other competitors will not automatically get access to bank statements or personal financial documents.

3. Verification workflow
This is how I envision the reviewer interface:

Earning awaiting verification

Pending review
Example submission

GH₵850.00
Freelance website development

Verification checklist

Payment received

Evidence attached
Income source

Evidence attached
Expenses declared

Reviewed
Duplicate check

No match found
Reviewer actions

Approve
Reject
Request more information
Flag for dispute
Illustrative interface, not an actual verified transaction.
A submission should never be automatically approved simply because an image was uploaded.

We'll also include duplicate detection using file fingerprints, transaction references, dates and amounts. Automated checks can flag suspicious records, but a human reviewer makes the final decision.

For transparency, reviewers' decisions will be recorded in an audit history.

4. One important verification decision
We need to decide how many people must approve an earning.

Consider a group containing 10 members. One member submits GH₵2,000 in earnings.

Should that submission require:

How many independent approvals are required?


One independent reviewer

One eligible person reviews and decides. Faster and simpler, especially for small groups.


Two independent reviewers

Two different people must approve the same submission.


Configurable per group

Group owners choose one or two reviewers depending on their group's preferences.

What happens in a group with only two members when one submits earnings?


The other member can review and approve.

An independent external reviewer is required.

The platform provides a neutral review process.
My recommendation is configurable approvals, with one independent reviewer as the default. For two-person groups, the other participant should be allowed to review their friend's submission, even if they are an ordinary member, without gaining unnecessary administrative powers.

This keeps the original two-friend competition practical while allowing bigger public competitions to have stronger verification.

After this, we'll design the complete anti-cheating system, disputes, appeals and leaderboard integrity rules.

Verification approvals: configurable. Two-member group handling: other. Continue defining the verification system.
Perfect. This gives us flexibility for small competitions and stronger verification for larger communities.

I'm locking in configurable approval requirements and the two-member exception.

1. Verification approval architecture
Decision confirmed
Each competition group will have its own verification settings.

Setting

Behaviour

One approval

One eligible independent reviewer must approve

Two approvals

Two different reviewers must approve

Two-member group

The other member reviews the submission

Self-review

Always prohibited

Reviewer permissions

Can be granted separately from administrative roles

Approval history

Permanently recorded in the audit trail

One important detail: an ordinary member in a two-person group receives permission to review their friend's submission without becoming an administrator.

For groups requiring two approvals, the system must ensure that two eligible reviewers are available. We won't silently lower the requirement just because a group doesn't have enough reviewers.

2. Complete verification workflow
This is the proposed lifecycle of an earning submission.

1. Submission received

Evidence, income details and calculations stored
2. Automated integrity checks

Duplicate detection, required documents and calculation checks
3. Independent human review

Reviewer examines evidence and eligibility
Approved

Leaderboard updated
Rejected

Reason recorded
A request for more information returns the submission to the submitter for correction and resubmission.
For groups requiring two approvals, the first approval isn't enough to update the leaderboard. The second independent reviewer must also approve.

If reviewers disagree, the submission enters a separate review-disagreement state rather than being silently approved.

3. Anti-cheating and earnings integrity
I want us to take this seriously. A public competition system needs protection against dishonest participants, accidental duplication and even mistakes by administrators.

Here are the safeguards I'd build.

A. Duplicate earnings detection
The system should look for:

Identical transaction reference numbers.

The same evidence file submitted repeatedly.

Matching payment amounts and dates.

The same income event submitted multiple times.

Partial payments incorrectly recorded as separate completed earnings.

For example, someone receives GH₵1,000 from a customer and tries to submit that same transaction three times.

The system flags the possible duplicates.

We should distinguish legitimate recurring payments and instalments from duplicate claims.

B. Evidence integrity
Evidence should have:

Unique file fingerprints.

Upload timestamps.

Original file metadata where available.

Secure private storage.

An immutable history of attachments and replacements.

Editing an approved submission should not erase its original evidence.

C. Financial integrity
The system should flag:

Salary presented as freelance income.

Personal transfers presented as business income.

Loans presented as revenue.

Unrealised investment gains.

Withdrawals presented as profits.

Expenses omitted from profit calculations.

Refunds not reflected in earnings.

D. Administrative integrity
Even the owner must not have unlimited control over competition history.

For example:

An administrator cannot approve their own submission.

Approved earnings cannot be silently edited.

Removing a member doesn't erase their historical earnings.

Changing group settings does not rewrite previously approved records.

Administrative overrides require a reason and are logged.

My principle: Administrators manage competitions; they do not own the truth of the financial records.

4. Disputes and appeals
We need a proper dispute system.

Imagine someone submits GH₵1,500, but the reviewer rejects it because they believe part of the money came from employment.

The user should be able to challenge that decision.

I propose the following:

Rejection notification

The user sees the reason for rejection.

Appeal submission

The user explains why they disagree and can attach additional evidence.

Independent dispute review

A reviewer who did not make the original decision examines the case where possible.

Final decision

The appeal is approved, rejected or returned for additional information.

Permanent record

The original decision and appeal outcome remain visible in the audit history.

For larger groups, owners can designate dispute reviewers. For very small groups where independent internal review is impossible, we should provide a neutral platform-level dispute route.

5. Leaderboard integrity
This is another important architectural decision.

I propose that every group has two leaderboards:

Official leaderboard

Verified earnings
Only approved net earnings count.

01
Participant A

GH₵8,450

02
Participant B

GH₵6,200

03
Participant C

GH₵3,900

Pending earnings leaderboard

Not yet verified
Shows submitted amounts awaiting approval separately, so users can track their potential progress without influencing official rankings.

Additional leaderboard features:

Current rankings.

Earnings difference between competitors.

Weekly champions.

Monthly champions.

All-time champions.

Biggest weekly improvement.

Most consistent participant.

Highest verified single earning.

Competition history and archived leaderboards.

A disputed or reversed earning should be removed from the official total through a recorded adjustment, never through silent deletion.

6. More verification features I'd include
Feature

Purpose

Review queue

Shows submissions awaiting attention

Review workload

Shows how many submissions each reviewer has

Review deadlines

Reminds reviewers about outstanding submissions

Evidence viewer

Allows authorised reviewers to inspect attachments

Reviewer comments

Allows questions and explanations

Fraud flags

Highlights unusual submissions

Submission history

Records all previous decisions

Appeal centre

Handles rejected earning disputes

Audit log

Records important system and administrative actions

Verification analytics

Tracks approval rates and review times

One thing I would avoid is allowing AI to make final financial verification decisions. AI can assist with extracting information, checking arithmetic and highlighting suspicious patterns, but humans remain responsible for approval.

7. Next decision: What happens when a group competition ends?
We've defined how people join groups, make money, submit evidence and compete.

Now we need to define the competition lifecycle itself.

Consider a group created for the 2027 challenge. What happens on December 31, 2027?

1. What happens when a competition ends?


Archive the competition

Final rankings are published, the competition is locked and its history remains accessible. Members can start another competition.


Automatically restart

The same group continues with a fresh leaderboard and new competition period.


Keep it running indefinitely

The competition never officially ends unless the owner closes it.


Make it configurable

The group creator chooses between fixed-duration competitions and ongoing competitions.

2. Should a group support multiple competitions?


Yes. One group can run multiple separate competitions with independent leaderboards and histories.

No. One group can only have one competition at a time.
My recommendation is configurable competition duration and multiple competitions per group. That way, your friends can have a 2027 annual challenge, a separate 30-day challenge and monthly challenges without having to create completely new groups.

We're developing the foundations of a proper social competition platform here, not just a yearly money counter.

Competition lifecycle: configurable. Multiple competitions per group: separate. Continue planning.
Excellent. This gives us a proper distinction between a group and a competition.

I'm making this an important architectural principle:

A group is the community of people who know each other and compete together.

A competition is a specific earning challenge hosted inside that group.

A group can host multiple competitions, each with its own rules, dates, participants, leaderboard and winners.

Completing one competition does not destroy the group or its history.

1. Confirmed competition lifecycle
Decision confirmed
We'll support configurable competition durations:

Competition type

Example

Weekly

Earn the most in seven days

Monthly

January earning challenge

Quarterly

Three-month challenge

Annual

Make the most additional money in 2027

Custom

Any duration selected by the creator

Ongoing

No predetermined end date

Each competition will have its own lifecycle:

Draft

Competition being configured.

Scheduled

Created and awaiting its start date.

Active

Members submit earnings and compete.

Closing

Earning period has ended, but outstanding submissions can still be reviewed.

Completed

Final standings are calculated and winners announced.

Archived

Historical competition retained for future reference.

We should also support paused and cancelled states, with an audit record explaining the reason.

2. Competition-specific configuration
Every competition should be able to define:

Competition name and description.

Start and end dates.

Currency.

Eligible income categories.

Net profit calculation rules.

Evidence requirements.

Number of required approvals.

Submission deadlines.

Weekly and monthly reporting schedules.

Leaderboard visibility.

Winner determination rules.

Competition announcements.

Achievement and reward settings.

One particularly important design choice: group-level rules can provide defaults, but individual competitions can have their own settings. That way, your group can run a relaxed monthly challenge and a stricter annual challenge simultaneously.

3. How should competition participation work?
Let's imagine Group A has 10 members.

The group creates two competitions:

2027 Money Challenge: All year.

January ₵5,000 Sprint: One month.

Should someone who belongs to Group A automatically participate in both competitions?

My recommendation is individual competition enrolment. Membership in a group should not automatically force someone into every competition hosted there.

Choose the participation model


All group members automatically enter every competition.

Members choose which competitions they want to join.

The competition creator decides whether participation is automatic or optional.
I also want us to preserve competition history even when members leave a group. Their historical participation, approved earnings and final rankings should remain intact.

After this decision, we'll define how earnings flow into simultaneous competitions, weekly and monthly winner calculations, and the notification and accountability systems.

Competition participation model: optin. Continue planning.
Locked in. Competition participation will be opt-in.

This means joining a group does not automatically enrol someone in every competition hosted by that group.

1. How participation will work
Consider this example:

Group A – Business Friends

You

Group member
2027 Money Challenge

January – December 2027
Joined
January ₵5,000 Sprint

1 – 31 January
Not joined
30-Day Business Challenge

Custom duration
Joined
You participate in two competitions without being forced into the third.
Additional rules I propose:

Users can join multiple competitions within one group.

Users can participate in competitions across different groups simultaneously.

A user can leave an active competition, subject to its rules.

Leaving a competition does not erase historical results.

Completed competitions remain available for viewing.

Group administrators can manage enrolment rules but cannot secretly enrol members without their consent.

2. How Earnings Vault entries will interact with competitions
This is an important technical detail.

Suppose you earn GH₵1,000 from a freelance project.

Your Earnings Vault stores the earning once.

That earning could then be submitted to:

Group A's annual competition.

Group A's monthly competition.

Group B's business competition.

Each competition has its own verification and leaderboard record.

The underlying earning must never be duplicated inside the same competition.

We will also distinguish between:

Personal earnings: Your actual unique earnings, counted once in your personal analytics.

Competition earnings: Earnings allocated to individual competitions, which may legitimately include the same income event across separate competitions.

That distinction prevents misleading personal financial statistics.

3. How should earnings enter competitions?
I see three possible approaches.

Choose the earnings allocation method


Automatic allocation

Every eligible earning automatically enters all active competitions the user has joined.


Manual allocation

Every time a user records earnings, they choose exactly which competitions should receive them.


Automatic with user control

The system automatically selects all eligible competitions, but the user can remove competitions before submitting the earning.

My recommendation is the third option. It offers convenience without taking control away from the user.

4. What we're approaching next
Once allocation is settled, we'll plan the competition experience itself:

Module

Planned functionality

Live leaderboard

Current verified rankings

Weekly champions

Highest weekly net earnings

Monthly champions

Highest monthly net earnings

Annual champions

Overall competition winners

Earnings streaks

Consecutive weeks of participation

Challenges

Individual and group earning challenges

Personal targets

Weekly, monthly and annual goals

Strategy sharing

Members exchange money-making ideas

Notifications

Reminders, achievements and ranking changes

Competition statistics

Progress, historical performance and comparisons

I also want a dedicated Sunday Accountability Report inspired by the original TikTok idea. It should show what everyone earned, what changed during the week, who won and what everyone plans to achieve next week.

We're gradually turning this into a complete product specification rather than just a feature list.

Earnings allocation preference: auto_select. Continue planning.
Perfect. We'll use Automatic Allocation with User Control.

Decision confirmed
1. How automatic earnings allocation will work
When a user records an earning in their Earnings Vault:

The system identifies all active competitions they've joined.

It identifies which competitions accept that earning based on their dates and eligibility rules.

It automatically selects those competitions.

The user can remove any competition they don't want to include.

The user submits the earning once.

Each selected competition receives its own submission for verification.

For example:

New earning

GH₵1,200
Freelance software development

Eligible competitions

2027 Annual Challenge

Selected
January Money Sprint

Selected
Business Friends Challenge

Selected
December 2026 Challenge

Not eligible
Illustrative allocation. The user retains control before submission.
One important safeguard: once a submission has been approved, changing its allocation must require a controlled amendment and an audit record. We shouldn't allow someone to remove an earning from a competition simply because they're losing.

2. How we'll organise competition rankings
I propose three levels of ranking:

Ranking

What it measures

Weekly

Approved net earnings within each competition week

Monthly

Approved net earnings within each competition month

Overall

Cumulative approved net earnings throughout the competition

We'll also have special recognition categories:

Weekly champion.

Monthly champion.

Overall champion.

Biggest improvement.

Most consistent participant.

Highest single verified earning.

Most challenges completed.

Sunday Accountability Report
This will be one of the signature features of the application.

Every Sunday, each competition can generate a report containing:

Participant earnings for the week.

Current leaderboard positions.

Previous week's rankings.

Weekly winner.

Outstanding verification submissions.

Challenges completed.

Progress towards individual targets.

Motivational message and next week's objectives.

We should distinguish provisional standings from official winners. An earning still awaiting approval cannot determine an official weekly victory.

3. One important issue: Multiple currencies
Because this is going to be a public platform, we shouldn't assume that everyone will use Ghana cedis.

Imagine:

One participant earns GH₵2,000.

Another earns $200.

Another earns £150.

We need a fair way to compare these amounts.

My recommendation is:

Each competition chooses one base currency, such as GHS, USD, GBP or EUR. Members can submit earnings in other currencies, but the system converts them into the competition's currency.

The conversion rate would be based on the date the money was actually received and saved as a permanent record, so historical leaderboards don't change when exchange rates fluctuate.

Would you agree with this approach, or should everyone be required to submit earnings in the competition's selected currency?

i agree with your recommendation i see that it would be better that way
Agreed. This is now a confirmed feature of the platform.

1. Multi-currency earnings system
Decision confirmed
Every competition will have a base currency selected by its creator.

For example:

Group A's annual competition uses GHS.

Group B's business competition uses USD.

Group C's international competition uses GBP.

A participant can still record earnings in any supported currency.

How conversion will work
Suppose someone receives €100 but participates in a competition using GHS.

The Earnings Vault records:

Field

Value

Original amount

€100

Original currency

EUR

Base competition currency

GHS

Exchange rate

Recorded historical rate

Converted amount

Calculated GHS equivalent

The application will preserve the original amount and the exchange rate used.

Important financial rules:

Exchange rates must be recorded, not continuously recalculated.

Income and expenses should be converted using their respective transaction dates.

Historical leaderboard results must not fluctuate with today's exchange rate.

Users cannot manually manipulate the exchange rate.

Conversion differences and rounding must be handled consistently.

We'll include a supported currency list and a reliable exchange-rate provider in the technical specification.

2. Let's design the weekly accountability system
This is where the application starts to feel like the original challenge in the TikTok video.

I want Sunday to become a special day in the application.

Sunday Accountability

Signature feature
Weekly wrap-up
Illustrative report

Your weekly earnings
GH₵850
Your position
#2
Challenges completed
3
Weekly target
85%
This week's highlights

Your earnings increased by 15%.

You completed three challenges.

You moved up one leaderboard position.

You have one submission awaiting verification.

Next week's goal: GH₵1,000

Other features will include weekly winner announcements, group-wide reports, personal progress summaries, reminders and weekly goal-setting.

3. How should the weekly cycle work?
We need to establish the rules for when a week starts and ends.

My recommendation:

Monday to Sunday.

Sunday is the weekly accountability and reporting day.

Groups can select their own timezone.

Every competition uses its configured timezone to calculate its reporting periods.

Users can receive reminders before the weekly deadline.

For international groups, this prevents someone in Ghana and another in the UK from having conflicting interpretations of when the competition week ends.

1. When should the competition week start?


Monday – Sunday (recommended)

Sunday – Saturday

Configurable by competition creator
2. When should weekly earnings submissions close?


Sunday at 11:59 PM

Monday at 11:59 PM (grace period)

Configurable by competition creator
3. Which timezone should determine deadlines?


Competition's timezone

Group owner's timezone

Each participant's local timezone
One additional rule I'll build into the specification: earnings are assigned to the period when they were actually received, not simply the date someone submits them. This prevents participants from holding old earnings and submitting them in a more convenient week.

We're getting closer to defining the full competition engine.

Weekly cycle: monday. Submission deadline: sunday. Timezone: competition. Continue planning.
Excellent. The weekly accountability system is now defined.

Weekly rules confirmed
1. Official weekly cycle
Every competition will follow this structure:

Setting

Rule

Week begins

Monday, 12:00 AM

Week ends

Sunday, 11:59 PM

Submission deadline

Sunday, 11:59 PM

Timezone

Competition's configured timezone

Reporting

After the weekly period closes

Weekly winner

Highest approved net earnings

All dates and times will be interpreted using the competition's timezone.

An important distinction
We need to separate the earning date from the submission date.

For example:

Someone receives GH₵500 on Friday.

They submit the earning on Sunday.

The earning belongs to that week's competition period.

The submission is reviewed and approved on Tuesday.

The weekly leaderboard can then update retrospectively.

We will preserve provisional and final weekly standings so that outstanding verification doesn't produce misleading winners.

Sunday accountability report: The report can be prepared after the Sunday deadline and delivered automatically at the start of Monday. Members can also access their weekly progress throughout Sunday.

2. The Challenges Engine
I want challenges to become one of the most engaging parts of the application.

Instead of simply showing people a leaderboard, we should continuously give them things to work towards.

I propose six challenge categories.

Ranking ETF 2026 — TOP 5 dla Polaka: VWCE, IWDA, CSPX, VUSA
1. Earnings challenges

Example: Generate GH₵1,000 in verified net earnings within seven days.

Die Streaks – So baust du dauerhafte Lerngewohnheiten auf – Athenify
2. Consistency challenges

Example: Record eligible earnings for four consecutive weeks.

Founder Illustrations - Free Download in SVG, PNG
3. Business-building challenges

Example: Launch a side business and secure your first paying customer.

Leni Akademie – kurzy, rekvalifikace a vzdělávání pro moderní pracovní svět
4. Skill-development challenges

Example: Learn a marketable skill and earn your first income from it.

Freunde Zeigen Aufeinander Illustrationen – Kostenloser Download in SVG, PNG
5. Community challenges

Example: The entire group collectively generates GH₵10,000 in a month.

E-sport and cybersport concept. Professional gamers at video game online tournament competing  for trophy. VS. Modern flat cartoon style. Vector illustration on white background
6. Head-to-head challenges

Example: Two members compete to generate the most verified net earnings in 14 days.

Challenge functionality
Every challenge should support:

Name and description.

Challenge category.

Start and end dates.

Financial targets or completion criteria.

Eligible participants.

Progress tracking.

Evidence requirements where applicable.

Automatic completion detection where possible.

Manual completion review where necessary.

Rewards, points, badges and recognition.

Challenge history and statistics.

I also propose a distinction between monetary and non-monetary achievements. For example, completing a learning challenge can earn a badge, but it cannot artificially increase someone's financial leaderboard position.

3. Challenge creation and management
Here's the decision I want us to make next.

Who should be allowed to create challenges?


Owners and administrators only

Members can participate, but only group leadership creates challenges.


Every group member

Anyone can create challenges, which may be made available to the group after publication or approval.


Hybrid system

Owners and administrators create official challenges. Members can create personal challenges, propose group challenges and invite others to participate.

My recommendation is the hybrid system. It gives the group structure without making the application feel controlled entirely by administrators.

Next, we'll define the rewards and gamification system: XP, levels, badges, streaks, achievements, seasonal awards and weekly champion recognition. I want those features to motivate people without allowing someone to win the financial competition simply by collecting points.

Challenge creation permissions: hybrid. Continue planning.
Locked in. We'll use the Hybrid Challenge Management System.

This gives ordinary members the freedom to initiate challenges while keeping official group competitions organised.

1. Challenge permissions
Decision confirmed
Challenge type

Who can create it?

Approval

Official group challenge

Owner / Administrator

Can publish

Personal challenge

Any member

No approval needed

Community challenge proposal

Any member

Admin approval

Head-to-head challenge

Any member

Opponent must accept

Group-wide challenge

Owner / Administrator

Can publish

Members should also be able to propose challenges to administrators, duplicate existing challenge templates and invite other members into personal challenges.

Challenge creators cannot verify their own completion evidence.

2. Gamification and rewards system
I want us to build a substantial gamification engine, but with one important principle:

Money determines the financial winner. Gamification measures participation, consistency, learning and achievement.

We will keep these as separate ranking systems.

Example participant profile

Finance Fox — Ossama Awan
Participant

Level 12 · Builder
2,450 XP · 550 XP to next level

7
Badges
5
Week streak
18
Challenges
3. XP and levels
XP (experience points) will reward meaningful activity.

Proposed XP activities:

Activity

Proposed XP

Complete weekly accountability check-in

20

Approved income submission

30

Complete a personal challenge

40

Complete an official group challenge

75

Complete a skill-development challenge

100

Maintain a four-week activity streak

100

Submit a useful strategy approved by group moderators

25

These are initial balancing values, not final rules.

We should introduce weekly XP earning limits for repeatable activities to prevent people from farming points.

XP should never:

Increase actual earnings.

Change financial leaderboard positions.

Override verification.

Be awarded for submitting fraudulent or rejected earnings.

4. Badges and achievements
Sports Medicine SEO Agency To Grow Your Practice
First Steps

First approved earning.
Golden Trophy Achievement Reward
Weekly Champion

Win a weekly competition.
streak flame achievement badge (6) | Images :: Behance
Consistency King

Maintain a long activity streak.
Badge Trophy Diamond 3 Icon | Badge Trophy Iconpack | Icon Archive
Big Milestone

Reach a verified earnings milestone.
Other achievement categories could include:

Business building.

Financial milestones.

Learning and skill development.

Consistency.

Challenge completion.

Community participation.

Competition victories.

Personal improvement.

Some badges can be rare or seasonal.

5. Streak system
I recommend measuring meaningful weekly participation rather than forcing everyone to earn money every single week.

A streak could be maintained by completing a weekly accountability check-in, with additional recognition for earning during that week.

This avoids punishing someone who is learning, developing a business or experiencing a temporary slow period.

We'll support streak freezes or grace periods as configurable group features.

6. Awards and recognition
We can have several recognition systems:

Award

Recognition

Weekly Champion

Highest approved weekly net earnings

Monthly Champion

Highest approved monthly net earnings

Overall Champion

Competition winner

Most Improved

Biggest improvement against previous performance

Consistency Award

Strongest participation consistency

Challenge Master

Most successfully completed challenges

Community Contributor

Valuable strategies and contributions

Breakthrough Award

Significant personal milestone

Awards should have permanent records on participant profiles and competition history.

7. An important product decision: Rewards
There are two possible directions for the reward system.

Option A — Digital rewards: XP, badges, levels, titles, trophies and public recognition. No money or physical prizes are managed through the application.

Option B — Expanded rewards: All digital rewards plus group-created real-world rewards, such as a winner receiving a gift, dinner, cash prize or sponsored reward. The app tracks the reward, winner and fulfilment status, but doesn't necessarily handle the payment.

My recommendation is Option B, while keeping monetary earnings and prizes completely separate. Someone winning a GH₵500 prize must not automatically have that GH₵500 added to their income leaderboard.

Should we adopt Option B?

yes
Let's do Option B. 🔥

We're officially introducing an Expanded Rewards & Recognition System.

This means the platform won't just measure who made the most money. It will also give groups the ability to motivate participants with real-world incentives.

Decision confirmed
1. Two separate reward systems
We must keep these completely separate.

Digital rewards

XP, badges, levels, streaks, achievements, trophies and profile titles.

These recognise activity and accomplishments.
Real-world rewards

Cash prizes, dinners, gadgets, gift cards, sponsored rewards and other physical or monetary prizes.

These recognise competition victories and other achievements.
Critical rule: Winning a GH₵500 competition prize does not automatically add GH₵500 to someone's earnings leaderboard. Prizes and independently generated income are different financial events.

2. Reward management features
Each group should be able to:

Create custom rewards.

Attach rewards to competitions or challenges.

Specify the winning criteria.

Assign a prize value where applicable.

Identify whether a reward is cash, physical, digital or an experience.

Record the sponsor or person providing it.

Announce winners.

Track whether a reward has been delivered.

Retain historical reward records.

We should also support rewards with no monetary value, such as certificates, special profile titles and recognition.

3. Reward lifecycle
Every real-world reward will have a tracking status:

Draft
Available
Awarded
Awaiting fulfilment
Fulfilled
Cancelled
The winner should be able to acknowledge receipt, and the provider should be able to attach proof of fulfilment where appropriate.

4. One important decision: Prize payments
Should the application actually handle money being paid to winners, or should it only manage and track the rewards?


A. Track rewards only (recommended for V1)

Groups arrange payments and deliveries themselves. The application records the winner and fulfilment.


B. Integrated payments

Members can contribute to prize pools and winners can receive payments through supported payment providers.


C. Both

Groups can choose manual fulfilment or integrated payments.

My recommendation is A for the first release. Handling prize money introduces additional payment-security, refund, fraud and regulatory responsibilities. We can design the architecture so integrated payments can be introduced later without rebuilding the reward system.

Next, we'll plan the social experience: profiles, activity feeds, comments, private groups, direct messages, notifications and community interaction.

Prize payment approach: tracking. Continue planning.
Locked in. Real-world rewards will be tracked, not paid through the application in V1.

Decision confirmed
Groups will organise their own prizes and payments. Our application will manage the reward records, winners, announcements and fulfilment status.

This keeps the first release manageable while leaving room for payment integrations later.

1. Social and community system
Now I want to give the application a proper social experience.

It shouldn't feel like an accounting application where people only enter numbers and stare at charts. It should feel like a community where people motivate each other, share ideas and compete.

I propose six social modules.

A. Personal profiles
Bitcraft AI — AI Intelligence Suite for Fitness & Wellness
Alex Morgan

@alexbuilds

Active competitor
Building businesses, learning new skills and making things happen.

12
Level
8
Badges
6
Challenges
Achievements

First earning
Weekly winner
Consistency
Illustrative profile design.
Profiles will support:

Unique usernames.

Display names and profile pictures.

Short biographies.

Skills and interests.

Achievements and badges.

Competition participation history.

Challenge history.

Personal milestones.

Privacy settings.

B. Group activity feed
Every group gets its own activity feed.

Members can see things such as:

Someone submitted an earning.

An earning was approved.

Someone won a weekly challenge.

A new challenge was created.

A member achieved a milestone.

The group reached a collective target.

Weekly winners were announced.

Someone shared a money-making strategy.

Users can react, comment and reply to posts.

Importantly, uploading financial evidence will never automatically publish that evidence to the group feed.

C. Group chat and messaging
I propose:

Group conversations.

One-to-one messaging.

Replies and reactions.

Image and document sharing.

Message notifications.

Message reporting and blocking.

Moderation tools.

D. Strategy-sharing hub
This deserves its own module.

Members can publish posts explaining how they're making money, what businesses they are exploring, useful resources and lessons from failed attempts.

We could support categories such as:

Category

Examples

Business ideas

New business opportunities

Freelancing

Finding clients

Online income

Digital products, affiliate marketing

Investments

Investment experiences and research

Skills

Learning marketable skills

Lessons learned

Mistakes and success stories

Resources

Tools, websites and learning materials

Posts can receive reactions, comments, bookmarks and community feedback.

E. Group announcements
Owners and administrators can publish important announcements.

Examples include new competition rules, upcoming deadlines, weekly winner announcements and group events.

F. Notifications
Notification centre

You won the weekly challenge!

Your verified earnings ranked first this week.
Earning approved

Your GH₵500 submission has been approved.
Weekly accountability reminder

Your Sunday reporting deadline is approaching.
Illustrative notification centre.
Notification channels will include:

In-app notifications.

Browser and PWA push notifications.

Optional email notifications.

Users will control notification preferences, quiet hours and which groups can send them notifications.

2. Group privacy and public visibility
There is an important distinction we haven't settled yet.

A public group should be discoverable, but that doesn't necessarily mean its financial records and conversations should be visible to the entire internet.

My proposed privacy defaults:

Anyone can discover a public group's listing.

Visitors can see its name, description and joining requirements.

Only authorised members can see private evidence.

Members can control what earnings information appears on their profiles.

Group administrators can configure public-facing content.

What should non-members see when they discover a public group?

A. Basic group listing only

Visitors see the name, description, member count and joining options. Leaderboards and activity feeds remain private.


B. Public leaderboard preview

Visitors can also see member rankings and approved earnings, but not evidence or private discussions.


C. Fully public community

Visitors can view public posts, discussions, profiles and leaderboards.


D. Configurable visibility (my recommendation)

Group creators choose what becomes publicly visible. Sensitive financial evidence always remains protected.

3. What comes after social features?
Our next planning modules will be:

Analytics: Personal dashboards, group statistics, earnings trends and performance comparisons.

Export centre: Excel, CSV, downloadable reports and competition summaries.

PWA experience: Installation, offline functionality, caching and synchronisation.

Security: Authentication, permissions, privacy, file protection and anti-fraud.

Product design: Branding, application name, mascot, colours, logo and complete screen layouts.

Technical architecture: Database schema, APIs, integrations, hosting and deployment.

Development roadmap: Phases, sprints, testing and acceptance criteria.

We're building the full specification before touching the implementation. I also want the final docs/ folder to include every confirmed decision and clearly identify anything still awaiting a decision.

Public group visibility: configurable. Continue planning the social system.
Excellent. We'll make public visibility configurable at the group level.

This means two groups can operate completely differently even though they use the same platform.

For example, one group might be completely private, while another wants to showcase its leaderboard publicly to attract new members.

1. Confirmed social architecture
Decision confirmed
We'll organise the social experience into separate spaces.

Group community

Private or configurable public community space
Activity feed

Member activities, achievements and competition updates
Strategy hub

Business ideas, lessons, resources and income strategies
Messaging

Group discussions and individual conversations
Announcements

Official notices from group leadership
2. Group activity feed
The feed should feel alive rather than simply displaying a list of transactions.

Members will be able to publish ordinary posts, share achievements, celebrate milestones and discuss their progress.

Proposed post types:

Post type

Functionality

Text posts

Share thoughts and updates

Achievement posts

Celebrate badges and milestones

Challenge posts

Share challenge progress

Strategy posts

Share business and income ideas

Questions

Ask the community for help

Polls

Let members vote on ideas

Resource posts

Share useful tools and websites

Competition updates

Automatically announce important events

Interactions will include reactions, comments, replies, bookmarks and sharing within permitted group spaces.

Users can also edit or delete their ordinary posts, subject to moderation and retention rules.

3. Strategy hub
I want this to be one of the most valuable parts of the platform.

Imagine someone discovers an effective way to earn money through digital products. They publish a breakdown explaining:

What they did.

Which tools they used.

How they found customers.

Their starting costs.

What worked.

What failed.

Lessons others can apply.

Other participants can comment, ask questions and bookmark the strategy.

We can introduce tags such as:

Freelancing E-commerce Investing Digital Products Content Creation Real Estate Affiliate Marketing Technology

Eventually, we can make the Strategy Hub searchable across groups, with the author's permission and appropriate privacy settings.

4. Messaging system
The proposed messaging functionality includes:

Group conversations

Dedicated group chat.

Message replies and reactions.

Image and document attachments.

Pinned messages.

Member mentions.

Unread message indicators.

Direct messaging

Private one-to-one conversations.

Read status.

Message reactions.

Media sharing.

Message reporting and blocking.

Notifications

New messages.

Mentions.

Replies.

Group announcements.

Challenge invitations.

I recommend limiting direct messages from strangers by default, while allowing users to adjust their privacy settings.

5. Public visibility controls
Rather than one simple public/private switch, I want granular settings.

Public-facing element

Configurable?

Group name and description

Yes

Group member count

Yes

Group leaderboard

Yes

Approved earnings summaries

Yes

Activity feed

Yes

Strategy posts

Yes

Member directory

Yes

Competition information

Yes

Individual profiles

User-controlled

Financial evidence

Never public

One additional protection: a user's personal privacy settings must be respected even when their group is public.

An administrator cannot make someone's private bank statement or uploaded evidence publicly accessible.

6. Member safety and moderation
Because this is a public platform, we need a proper community-management system.

I propose:

Report posts and comments.

Report members.

Block users.

Mute users and conversations.

Remove inappropriate content.

Temporarily suspend members.

Permanently ban members from a group.

Platform-level suspension for serious violations.

Moderation history and audit trails.

Community guidelines.

Anti-spam protections.

Group moderation and platform moderation will be separate.

A group administrator can manage their community, but cannot suspend someone's entire platform account without appropriate platform-level authority.

7. Important social-system decision: Earnings transparency
This is something we should settle carefully.

When someone submits an earning of GH₵1,500 and it gets approved, how much should their fellow competitors be able to see?

Consider these three approaches:

A. Full group transparency

Everyone in the competition sees the approved amount, income category and earning date. Supporting evidence remains private.

B. Leaderboard-only transparency

Everyone sees the total approved earnings and rankings, but individual earning records remain private.

C. Configurable transparency (my recommendation)

Each competition decides what information is visible. Participants can also control whether individual earning announcements appear in the social feed, while official competition rules preserve the information necessary for fair verification.

My recommendation is C. It balances healthy competition with financial privacy.

What level of earnings transparency should we adopt?

After this, we'll move into analytics, reporting, Excel/CSV exports and the complete PWA offline experience.

option c it gives the most and makes more sense
Agreed. We're adopting Option C: Configurable Earnings Transparency.

I also agree with your reasoning. Different friendship groups have different comfort levels when it comes to sharing financial information.

Decision confirmed
1. Earnings transparency architecture
Every competition can configure its visibility settings.

Information

Visibility

Overall leaderboard

Configurable

Total approved earnings

Configurable

Individual earning amounts

Configurable

Income categories

Configurable

Earning dates

Configurable

Individual earning announcements

Configurable

Supporting evidence

Private, authorised reviewers only

Verification history

Restricted to authorised people

We'll support three visibility presets:

Private competition: Members see rankings and permitted summaries, but not individual earning records.

Competitive transparency: Members see approved amounts, income categories and dates.

Full competition transparency: Members see the permitted details of every approved earning.

Users will also have personal privacy controls, so participation in a public group never means automatically exposing sensitive financial documents.

An important distinction: privacy settings cannot be used to hide information from authorised reviewers or alter official competition calculations.

2. Analytics and performance centre
Now let's give the application a proper analytics engine.

I don't want the dashboard to simply show how much money someone has earned. It should help them understand how they're making money, which methods are working and where they should improve.

I propose four analytics sections.

A. Personal analytics
Your financial performance

Illustrative dashboard
Total net earnings
GH₵12,450
This month
GH₵2,850
Income sources
5
Active competitions
3
Earnings over time

Illustrative monthly cumulative net earnings.

GH₵0
GH₵2K
GH₵4K
GH₵6K
GH₵8K
Jan
Feb
Mar
Apr
May
Jun
Jan: Net earnings GH₵500
Feb: Net earnings GH₵1.2K
Mar: Net earnings GH₵1.9K
Apr: Net earnings GH₵3.4K
May: Net earnings GH₵4.2K
Jun: Net earnings GH₵6.1K
Sample figures for design illustration, not actual user financial data.
Personal analytics should include:

Total verified net earnings.

Gross income and expenses.

Monthly and weekly performance.

Income-source breakdown.

Earnings trends.

Best-performing income sources.

Average weekly earnings.

Investment and passive income performance.

Competition participation history.

Outstanding and rejected submissions.

B. Group analytics
Group administrators and authorised members can see:

Total group earnings generated.

Group performance trends.

Number of active competitors.

Weekly and monthly participation.

Challenge completion rates.

Top-performing income categories.

Verification approval and rejection statistics.

Competition participation rates.

Privacy settings must be respected when displaying individual-level breakdowns.

C. Competition analytics
Each competition gets its own statistics:

Overall earnings generated.

Individual participant performance.

Weekly and monthly trends.

Leaderboard position changes.

Earnings milestones.

Competition progress.

Weekly winner history.

Monthly winner history.

Final competition results.

D. Challenge analytics
We should also measure:

Challenges created.

Challenges completed.

Completion rates.

Participation rates.

Most popular challenge categories.

Group challenges versus individual challenges.

Achievement and reward statistics.

This will help group creators identify which activities actually motivate participants.

3. Export and reporting centre
This was one of your original requirements, and I want to make it a complete module rather than just adding a download button.

Export centre

Glaido | Universal Dictation
Excel (.xlsx)

Formatted workbooks with multiple sheets, summaries, tables and calculations.
Planned
CSV file icon. CSV data. Vector.
CSV (.csv)

Simple structured data for spreadsheets and other applications.
Planned
Simple PDF extension file icon. Electronic Document. Vector.
PDF reports

Readable competition summaries, winner announcements and personal reports.
Recommended addition
Proposed Excel workbook structure
For example, an annual competition export could contain:

Worksheet

Contents

Summary

Competition overview and final standings

Leaderboard

Participant rankings

Earnings

Approved income records

Expenses

Eligible expenses

Weekly Reports

Weekly performance

Monthly Reports

Monthly performance

Challenges

Challenge participation and results

Awards

Winners and achievements

Verification

Submission statuses and review history

We should also support custom export filters, such as date ranges, members, income categories, currencies, competitions and verification statuses.

Exports must respect access permissions. Evidence documents and private financial information should never be bundled into ordinary exports without explicit authorisation.

My proposed additional reporting features
Automatically generated Sunday accountability reports.

Monthly financial summaries.

Annual competition reports.

Personal earnings statements.

Group performance reports.

Downloadable winner certificates.

Competition history archives.

All reports should clearly distinguish approved earnings from pending, rejected and disputed submissions.

4. Export permissions
My recommended permission structure is:

Role

Export permissions

Member

Personal earnings and personal reports

Moderator

Personal reports and authorised moderation reports

Administrator

Group and competition reports

Owner

All permitted group reports

Platform administrator

Platform-wide operational reports, subject to strict access controls

A user's private Earnings Vault records should not become accessible to a group administrator merely because they manage the group.

One decision before we move on: Do you agree with this export-permission structure?

After that, we'll plan the PWA installation experience, offline mode, background synchronisation, caching, push notifications and how the application behaves when internet connectivity disappears.

yes i agree with suppoting custom filters while the exports respecct access permissions and yes i agree to the export-premission structure it seems logical and understnadnig
Perfect. These decisions are now confirmed.

Our export system will have customisable reporting with strict permission-based access. We won't sacrifice financial privacy just to make reporting convenient.

The export centre will support Excel, CSV and PDF, including filtered reports, competition history, financial summaries, weekly reports and winner certificates.

One additional safeguard: exported files will include the report generation date, selected filters, reporting currency and relevant competition details so that historical reports can be understood later.

Next major module: Progressive Web App (PWA)
This is an important part of the project because I want users to install the application on their phones and computers and use it almost like a native application.

Our target experience is:

Installable on Android, iOS and desktop where supported.

Responsive across phones, tablets and computers.

Fast loading and smooth navigation.

Useful functionality even without internet.

Automatic data synchronisation when connectivity returns.

Push notifications where supported.

Proper loading screens, empty states, error handling and toast notifications.

3. Proposed PWA architecture
The PWA will have four main technical components.

Installed application

Mobile, tablet and desktop interface
Application shell

Pages, navigation, styling and assets
Local database

Offline drafts and queued actions
Service worker

Caching and offline resource handling
Sync engine

Uploads, retries and conflict handling
Online backend

Authentication, database, evidence storage and competition services
We'll use:

Web App Manifest: Application name, icons, theme, launch screen configuration and standalone display.

Service Worker: Application caching and offline resource handling.

IndexedDB: Persistent local storage for structured drafts and pending actions.

Cache API: Storage of application resources and selected responses.

Synchronisation engine: Controlled transfer of offline changes to the backend.

These are established PWA technologies. Next.js also has an official PWA implementation guide covering manifests, service workers, web push and installation. 

Next.js
+2

4. Offline functionality
I propose three offline levels.

Level 1 — Read offline

Essential
Users can revisit previously synchronised information:

Dashboard snapshots.

Competition details and rules.

Previously downloaded leaderboards.

Personal earnings history.

Saved challenges.

Previously viewed strategy posts.

Level 2 — Create offline

Essential
Users can prepare:

Earnings submissions.

Expense records.

Challenge updates.

Strategy posts.

Comments and messages.

Personal notes and goals.

These remain locally stored drafts until synchronisation.

Level 3 — Synchronise automatically

Advanced
When connectivity returns:

Pending submissions are uploaded.

Queued evidence is transferred.

Drafts are synchronised.

Messages are delivered.

Updated competition data is downloaded.

Users receive clear success or failure notifications.

There is one technical limitation we must respect: browser background synchronisation is not universally supported. Therefore, the app will also retry when it is reopened, regains focus or detects connectivity. We won't depend entirely on background sync. 

MDN
+1

5. Protecting financial integrity while offline
This part is especially important.

Offline submissions must never automatically become approved earnings.

Our proposed system:

User creates an earning offline.

It is saved locally as a draft.

The user sees a pending synchronisation indicator.

Internet returns and the application uploads the submission.

The backend validates the information and prevents duplicate processing.

The competition verification workflow begins.

The leaderboard updates only after the required human approvals.

Every queued action will have a unique identifier so that retrying a failed upload doesn't accidentally create multiple earnings.

We'll also distinguish between:

Saved locally.

Awaiting synchronisation.

Successfully synchronised.

Awaiting verification.

Approved or rejected.

The application must never display offline earnings as official verified winnings.

6. Installation and notifications
Progressive Web Apps (PWA) — FreeField latest documentation
Android

Install prompt where supported, home-screen icon, standalone experience and web push notifications where supported.

BART Time - Bay Area Rapid Transit Arrival Times
iPhone and iPad

Add to Home Screen through Safari and launch as a web app. Web push is supported for Home Screen web apps on iOS/iPadOS 16.4 and later, subject to permission. 

Apple Developer Documentation
+1

[DONE] Desktop App (PWA) - Ideas & Features - Fibery.io Community
Windows, macOS and other supported desktops

Installation through compatible browsers, separate application window and desktop notifications where supported.

We'll also design:

Custom application icons in multiple sizes.

Splash-screen branding.

An installation guide for users.

An install prompt that doesn't repeatedly annoy users.

App update notifications.

A graceful offline fallback screen.

A connection-status indicator.

A storage-management screen.

7. Let's settle the offline boundaries
My recommendation for V1 is to allow people to read previously synchronised information, prepare drafts, write messages and queue evidence uploads.

However, these actions should require an internet connection:

Creating accounts and authenticating for the first time.

Finalising an income submission.

Approving or rejecting earnings.

Changing competition rules.

Making official leaderboard calculations.

Awarding real-world prizes.

Performing administrative actions.

Does this offline functionality meet what you have in mind for V1?

I particularly want to get this right because offline support affects our database design, synchronisation architecture, security model and user experience.

Once we settle it, we'll move into security and privacy, including authentication, account recovery, permissions, data protection and fraud prevention.

yes the idea for version 1 offline mode is perfect so that the web app is not compleletly unusable when there is no internet
Perfect. That's exactly what we want.

The application must remain useful without internet, even if some operations have to wait until connectivity returns.

V1 offline approach approved
I'm recording this as a core product requirement, not an optional enhancement.

Confirmed offline capabilities
Functionality

V1 behaviour

Previously viewed dashboard

Available offline

Saved leaderboards

Available offline

Competition rules

Available offline

Personal earnings history

Available offline

Create earning records

Save as offline drafts

Upload evidence

Queue for synchronisation

Write messages and posts

Queue locally

Approve earnings

Internet required

Update official leaderboard

Internet required

Administrative actions

Internet required

We'll also have a persistent connection indicator:

Online
Offline
Syncing
Sync failed
The user should always know whether their information has actually reached the server. We won't show a success notification for an upload that is still waiting to synchronise.

Next: Security, privacy and account protection
This deserves considerable attention because we're handling financial information, identity details, private documents and public communities.

I want us to design security into the application from the beginning rather than adding it after development.

1. Proposed security architecture
These are the baseline requirements I recommend.

Area

Proposed protection

Authentication

Secure account authentication and session management

Database

Strict access policies for individual users and groups

Evidence storage

Private storage, authorised access and temporary download links

Permissions

Role-based access and group-specific permissions

Verification

No self-approval under any circumstances

Financial records

Controlled amendments and full audit history

API security

Server-side validation and authorisation

File uploads

File-type validation, size limits and malware scanning

Offline storage

Minimise sensitive local data and clear queued data appropriately

Backups

Scheduled backups and tested recovery procedures

Account recovery

Secure password recovery and account verification

Abuse protection

Rate limits, suspicious activity detection and account restrictions

Particularly important: Group isolation
Imagine you're in Groups A, B and C.

A user in Group A must not be able to access Group B's private conversations, financial submissions, evidence or administrative information just by changing a URL or manipulating a request.

We'll enforce this at the backend database and storage permission levels, not just hide things in the interface.

We'll also use an audit trail for sensitive actions, including changes to approved earnings, reviewer decisions, role changes, exports and ownership transfers.

2. The Earnings Vault needs additional protection
I propose that:

Users can only access their own private Earnings Vault.

Group reviewers see only the evidence required for their authorised reviews.

Public group visitors never receive access to private evidence.

Financial documents are not placed in ordinary public links.

Users can redact sensitive information before uploading documents.

Evidence access is logged.

Logout removes sensitive locally cached account data where practical.

Offline drafts and queued attachments are managed carefully, especially on shared devices.

We should never ask users for their bank passwords, Mobile Money PINs or complete payment-card credentials.

3. Account registration and authentication
My preferred setup is:

Email and password registration.

Email verification before full account activation.

Google sign-in for convenience.

Password reset through secure email verification.

Optional multi-factor authentication (MFA).

Stronger authentication requirements for privileged administrative accounts.

Session management, including viewing and revoking active sessions.

Protection against brute-force login attempts.

I would use Supabase Auth rather than building our own authentication system.

4. Let's decide how users should sign in
Which registration methods should V1 support?


Email and password only.

Google sign-in only.

Both email/password and Google sign-in.

Email/password, Google and Apple sign-in.
How should multi-factor authentication work?


Optional for everyone, strongly recommended.

Required for owners and administrators, optional for other members.

Required for every account.
My recommendation is email/password plus Google, with MFA required for privileged group administrators and optional for ordinary members initially.

After authentication, we'll establish the data privacy and retention policies, account deletion, user rights, community safety, platform administration and the legal considerations for operating a public income competition platform.

Those policies will be included in the documentation before we begin implementation.

V1 authentication methods: both. MFA policy: optional. Continue planning security and privacy.
Stopped thinking
i agree with the earnings vault and the account registration and authentication add this to the protection as well a timeout system where if the wrong password is entered too many times the account gets locked and the person must foret password and get a link to their email. and i dont mind we should use Supabase auth it would be better
V1 authentication methods: both. MFA policy: optional. Continue planning security and privacy.
1. Confirmed authentication architecture
Technology decision confirmed
We'll use Supabase Auth as the authentication provider.

Our V1 authentication methods will be:

Authentication method

V1 support

Email and password

Yes

Google sign-in

Yes

Email verification

Required

Password recovery

Yes

Multi-factor authentication

Optional

Session management

Yes

Login attempt protection

Yes

Supabase Auth supports password authentication, social sign-in, JWT-based sessions and integration with PostgreSQL's Row Level Security. 

Supabase Docs
+1

2. Your failed-password timeout system
I particularly like this addition. We don't want someone repeatedly guessing another user's password.

We'll introduce an Account Protection and Recovery System.

Illustrative login protection flow

User attempts to sign in

Email and password authentication
Password verification

Correct or incorrect credentials?
Correct

Login proceeds, subject to additional security checks.
Incorrect

Failed attempt recorded and risk evaluated.
Attempt threshold reached

Additional sign-in attempts restricted.
Account recovery required

Verified email receives a secure password reset link.
Password successfully reset

Password-based access is restored after verification.
Proposed protection rules
I suggest the following starting configuration:

Security event

Proposed response

1–2 incorrect passwords

Display an ordinary error

3–4 consecutive failures

Introduce a short cooldown

5 consecutive failures

Restrict password sign-in and require verified recovery

Repeated suspicious attempts

Additional rate limiting and CAPTCHA

Successful password recovery

Restore password-based access

These are proposed application thresholds, not existing Supabase defaults. We can tune them during testing.

An important security safeguard
I want to prevent an attacker from intentionally locking someone else's account simply by entering their email repeatedly.

Therefore, the system will use:

Account-level and IP-level attempt monitoring.

Progressive cooldowns.

CAPTCHA when suspicious behaviour is detected.

Rate limits on sign-in and recovery requests.

Generic error messages that don't reveal whether an account exists.

Email notifications about suspicious access attempts.

Verified password recovery before restoring restricted password access.

One technical distinction: Supabase already provides endpoint rate limits, but those are not a complete implementation of your requested account-specific lock-and-recovery workflow. We'll implement the additional application-level controls. Its documented defaults include 30 signup/sign-in/recovery requests per five minutes per IP and a 60-second interval between password recovery requests for an individual user. 

Supabase Docs
+1

For Google-only authentication, users will recover access through their Google account rather than being forced to reset a password that our application doesn't manage.

Production email configuration: We'll configure a proper transactional SMTP provider for verification and recovery messages. Supabase's built-in email service has a documented limit of two emails per hour, making it unsuitable for our intended production use. 

Supabase Docs
+1

3. Database-level security and group isolation
This is probably the most important backend security requirement.

We'll use Supabase PostgreSQL with Row Level Security (RLS) enabled on every exposed table that contains protected information.

The application will enforce the following rules:

Information

Who can access it?

Personal Earnings Vault

Its owner

Group membership

Authorised group members and administrators

Group conversations

Group members with access

Submitted evidence

Submitter and authorised reviewers

Approved earning summaries

According to competition visibility settings

Administrative records

Authorised administrators

Platform security records

Restricted platform security personnel

Important implementation rules
Database access policies must enforce permissions, not just the frontend.

Group A must never be able to access Group B's private records.

A removed member must immediately lose access to restricted group resources.

Users cannot change their own administrative permissions.

Ordinary profile metadata cannot be trusted for authorisation.

Administrative permissions must be checked against protected server-side records.

Supabase's current security guidance recommends enabling RLS, defining policies for each operation and testing both allowed and denied access. It also warns against using user-editable metadata as the source of trusted permissions. 

Supabase Docs
+1

I want us to make automated RLS security tests part of our development and deployment process.

4. Evidence and document protection
The Earnings Vault will contain some of the most sensitive information in the application.

We'll use Supabase Storage with private buckets.

Proposed storage organisation

Private evidence storage

payment-evidence/

income-source-evidence/

expense-receipts/

appeal-evidence/

Logical storage organisation; actual access is controlled through database policies.
Security requirements:

No public access to financial evidence.

Private storage buckets.

Temporary signed download links.

File size and file type restrictions.

Malware scanning before reviewer access.

Evidence access history.

Secure deletion and replacement procedures.

Protection against unauthorised file uploads.

File fingerprints to support duplicate detection.

Supabase Storage supports private buckets with RLS-controlled access and temporary signed URLs. 

Supabase Docs
+1

We'll also avoid allowing reviewers to download documents unnecessarily. They should be able to inspect evidence within the application wherever practical.

5. Financial record integrity
I want a strong distinction between editing ordinary user information and editing financial records.

For example, someone can update their profile biography whenever they like.

However, once an earning has been approved, its financial history must be protected.

Our proposed rules:

Approved submissions cannot be silently edited.

Corrections create recorded amendments.

Reversals create separate adjustment records.

The original submission remains available to authorised auditors.

Verification decisions are preserved.

Reviewers cannot approve their own earnings.

Administrative overrides require a documented reason.

Every important action records the actor, timestamp and affected record.

This is how we'll maintain trust in the leaderboard.

6. Privacy and personal data management
We need to design privacy around the fact that the platform will be public, while the financial information of individual users may be highly sensitive.

I propose these privacy principles:

Privacy by default: A new user's private financial records are not publicly visible.

User control: Participants control their profile visibility and personal information.

Purpose limitation: We collect information needed to operate the platform, manage competitions, prevent abuse and provide reports.

Limited administrative access: Group administrators don't automatically gain access to every user's personal financial records.

Data portability: Users can export their personal information.

Account control: Users can request account deletion.

Security transparency: Users can review important account and security activity.

We should also document the privacy implications of public groups, activity feeds, messaging, analytics and evidence uploads.

For a public release, we'll conduct a jurisdiction-specific privacy and data-protection review rather than assume that one country's rules cover every participant.

7. Account deletion and data retention
This is something we must design carefully.

Consider someone who participates in the 2027 competition, earns GH₵15,000, wins the competition and then decides to delete their account.

We have two competing responsibilities:

Respect the user's right to leave the platform and remove their personal information where appropriate.

Preserve enough historical competition information to prevent leaderboard manipulation and maintain legitimate competition records.

My proposed approach:

Personal account credentials and profile information are removed when deletion is completed.

Private evidence is deleted according to the applicable retention policy.

Historical competition results may retain anonymised information where necessary.

Private messages and personal content are handled through documented deletion policies.

Any data legally required to be retained is isolated and restricted.

The user receives a clear explanation before confirming deletion.

We should also support account deactivation separately from permanent deletion.

Proposed account lifecycle
Active account

Normal access and participation
Deactivated account

Temporarily disabled, recoverable by the owner
Deletion requested

Identity verification and deletion review
Deletion completed

Personal information removed or anonymised where appropriate; permitted historical records retained under documented rules
8. Backup and disaster recovery
We shouldn't risk losing competition histories or years of financial records.

Our requirements will include:

Scheduled database backups.

Evidence-storage backup and recovery procedures.

Database migration history.

Separate development, staging and production environments.

Documented disaster recovery procedures.

Regular restoration tests.

Monitoring for failed backups.

A recovery procedure for accidental administrative changes.

We'll choose the actual backup frequency and recovery targets after confirming the deployment budget and hosting plan.

9. Security testing strategy
Security will be tested throughout development, not only before release.

Test

What we're checking

Authentication tests

Login, registration, recovery and account lockout

RLS tests

Users cannot access unauthorised records

Group isolation tests

Different groups cannot access each other's private data

Permission tests

Roles cannot perform unauthorised actions

Evidence tests

Private files cannot be accessed by outsiders

Verification tests

Self-approval is impossible

Duplicate tests

Repeated earnings cannot inflate rankings

API tests

Invalid and unauthorised requests are rejected

Offline tests

Queued submissions cannot become approved automatically

Export tests

Private information cannot leak through reports

Recovery tests

Backups can actually restore the system

We should include automated tests for each of these in the repository.

10. One remaining privacy decision: Evidence retention
I want your uploaded financial evidence to be protected, but we also need to preserve it long enough to handle disputes, appeals and historical verification.

Consider this example:

You submit evidence for a 2027 competition. The competition ends on December 31, 2027. Someone challenges your earnings several months later.

How long should the platform retain the supporting documents?

Choose the evidence retention policy


12 months after the relevant competition ends.

24 months after the relevant competition ends. (My recommendation)

Keep evidence indefinitely while the account exists.

Allow competition-specific retention within a platform-wide maximum.
My recommendation is 24 months, with a possibility of earlier deletion when the evidence is no longer needed and no dispute, appeal or legitimate retention requirement remains.

Where we stand: We've now planned the authentication system, failed-login protection, Earnings Vault security, group isolation, evidence protection, financial record integrity, privacy, account deletion, backups and security testing.

After resolving evidence retention, we'll move into the platform administration system, monitoring, technical architecture and the final product identity.

Evidence retention policy: 24 months. Continue planning.
Stopped thinking
Evidence retention policy: 24 months. Continue planning.
Evidence retention confirmed
We'll adopt a 24-month evidence retention period, measured from the end of the relevant competition.

There is one important detail because of our Earnings Vault architecture: one earning can be associated with several competitions.

Final retention rules
Evidence remains available for 24 months after the relevant competition ends.

If an earning is submitted to multiple competitions, its evidence remains available until all applicable retention periods have expired.

An unresolved dispute, appeal, fraud investigation or applicable legal preservation requirement suspends scheduled deletion.

Once retention expires and no preservation requirement remains, evidence is securely deleted.

Retention and deletion actions are recorded in the audit history.

We will also document how deletion propagates through backups and disaster-recovery copies. A file should not remain accessible through an old backup simply because its main storage copy was deleted.

This gives us a predictable retention policy without keeping people's financial documents indefinitely.

Next: Platform administration and operations
We've designed the security of individual accounts and groups. Now we need to design the people responsible for operating the entire platform.

This is different from group administration.

A group owner manages their own community. A platform administrator manages the application itself.

1. Platform administration centre
The platform needs its own administrative dashboard, separate from every group's administration panel.

I propose four platform-level roles.

Platform role

Responsibilities

Platform Owner

Full platform configuration and ownership

Platform Administrator

Manage platform operations, users and system settings

Trust & Safety Moderator

Investigate reports, abuse, spam and violations

Support Agent

Help users with accounts, login and technical issues

Separation of responsibilities
This is important:

A support agent should not automatically see someone's financial evidence.

A moderator should not be able to alter approved earnings.

A platform administrator should not silently change competition results.

A group administrator should not gain platform-wide privileges.

Sensitive administrative operations must require a reason and generate an audit record.

For exceptional cases, authorised platform personnel can investigate a financial-integrity dispute, but any intervention must be recorded and must not erase the original evidence or decision.

2. Platform administration dashboard
I envision the following sections:

Platform Control Centre

Illustrative administrative navigation
User management

Accounts, suspensions and access
Group management

Public groups and moderation
Reports centre

Complaints and investigations
Security centre

Login activity and suspicious behaviour
System monitoring

Application health and failures
Audit logs

Administrative activity history
Data management

Retention, exports and deletion requests
Platform settings

Configuration and feature controls
3. Trust, safety and abuse prevention
Because anyone can register, create groups and interact with strangers, we need protection against:

Fake accounts.

Impersonation.

Spam groups.

Harassment and abusive messages.

Fraudulent earning submissions.

Manipulated evidence.

Repeated duplicate submissions.

Malicious links and file uploads.

Coordinated leaderboard manipulation.

Abusive administrators.

I propose a platform-wide reporting centre where users can report accounts, messages, groups, posts, challenges and suspected financial fraud.

Every report should have a status, assigned moderator, investigation notes, decision and appeal history.

Possible enforcement actions include warnings, content removal, temporary restrictions, group removal and account suspension.

4. System monitoring and reliability
The application should be able to detect problems before users start complaining.

We'll monitor:

Monitoring area

What we track

Application health

Availability and loading failures

Database

Query failures and performance

Authentication

Failed logins and suspicious attempts

File storage

Upload failures and capacity

Offline sync

Queued actions and failed synchronisations

Notifications

Failed email and push delivery

Security

Unusual access and permission violations

Exports

Failed report generation

Backups

Completion and recovery readiness

We'll also have severity levels for incidents, so a minor notification failure doesn't receive the same treatment as a suspected data breach.

Administrative logs must not contain passwords, authentication tokens or unnecessary financial-document contents.

5. Legal and data protection considerations
One important point because we're likely to launch this from Ghana.

Ghana's Data Protection Act, 2012 (Act 843) includes requirements around lawful collection, purpose limitation, data retention, deletion and protection of personal information. The Data Protection Commission also publishes compliance guidance and states that organisations acting as data controllers must register with the Commission. 

GhaLII
+2

This means our 24-month evidence policy needs a documented business justification and a privacy review before launch. It should not be treated as permission to retain every category of personal information for 24 months regardless of necessity.

We'll include these documents in the project:

Privacy Policy.

Terms and Conditions.

Community Guidelines.

Income Eligibility and Verification Policy.

Evidence Retention Policy.

Data Deletion Policy.

Appeals and Disputes Policy.

Security and Incident Response Policy.

Cookie and PWA Storage Notice.

We'll also consider the legal treatment of competition prizes, gambling-related income, investments, cross-border data processing and public financial information.

6. Preliminary technical architecture
Now that the security requirements are taking shape, I want to establish how all these modules will fit together.

My recommendation is a modular monolithic architecture for V1.

This means we build one properly organised application rather than immediately splitting everything into separate microservices.

Why?

We have a substantial feature list, but we don't need the complexity of maintaining multiple independently deployed services for our first release. We can keep separate business modules and their boundaries, allowing us to split particular workloads later as the platform grows.

Proposed system architecture
Presentation layer

Responsive web application and installable PWA
Application and business logic

Competition engine, Earnings Vault, verification, analytics, challenges and social services
Security and access control

Authentication, permissions, validation, audit logs and RLS policies
PostgreSQL

Relational records
File storage

Private evidence and media
Sync and jobs

Offline queues and scheduled tasks
Integrations

Email, push and exchange rates
Proposed technology choices
Component

Proposed technology

Frontend

Next.js + TypeScript

UI

Tailwind CSS + shadcn/ui

Database

Supabase PostgreSQL

Authentication

Supabase Auth

File storage

Supabase Storage

Realtime

Supabase Realtime where appropriate

PWA

Web manifest + service worker

Offline database

IndexedDB

Hosting

Vercel, subject to deployment evaluation

Charts

Recharts

Excel exports

ExcelJS

CSV exports

Dedicated CSV generation

PDF reports

Server-side PDF generation

Testing

Vitest + Playwright

Version control

GitHub

This stack is a strong candidate, not a final deployment commitment yet.

Next.js has an official PWA implementation guide covering installation, manifests, web push and service workers. 

Next.js
+1
 Supabase's current documentation also supports the private storage and RLS-based access architecture we've designed. 

Supabase Docs
+2

7. Application domains
I propose organising the code into these independent business domains:

Domain

Responsibility

Identity

Profiles and accounts

Groups

Creation, membership and roles

Competitions

Scheduling, configuration and participation

Earnings Vault

Income, expenses and financial records

Verification

Evidence reviews, approvals and appeals

Leaderboards

Ranking and winner calculations

Currency

Exchange rates and historical conversion

Challenges

Goals and activities

Gamification

XP, levels, badges and streaks

Community

Feeds, strategy posts and comments

Messaging

Group and private messaging

Rewards

Prizes and fulfilment records

Notifications

Email, push and in-app alerts

Analytics

Reports, statistics and exports

PWA

Caching and offline synchronisation

Administration

Platform management, safety and auditing

The financial calculations will be server-authoritative. The browser can display calculations and estimated totals, but only validated backend transactions can change official competition records.

This will be particularly important for multi-currency calculations, duplicate prevention, simultaneous competitions and retrospective approvals.

8. One decision about platform administration
For V1, I recommend that we create the complete four-role permission architecture, but initially operate with just the Platform Owner.

As the platform grows, you can assign administrators, moderators and support agents without redesigning the security system.

Would you prefer this approach, or should all four platform roles be available for assignment from the very first release?

After settling this, we'll move into the database architecture, including the actual tables, relationships, constraints, indexes and financial ledger. That's where we'll translate all our product decisions into a structure that can reliably support the entire application.

i see your reccomendation but i dont really understand it explain it better both options
Let me explain it using an example of how the application would operate after launch.

First, remember that we're talking about Platform Administration, not the administrators of individual competition groups.

You, as the platform owner, control the entire application. Group owners only control their respective communities.

We have four proposed platform roles:

Role

Main responsibility

Platform Owner

Complete platform ownership and control

Platform Administrator

Manages platform operations and users

Trust & Safety Moderator

Handles reports, abuse and investigations

Support Agent

Helps users with login and technical problems

Option A: Start with just the Platform Owner
My recommendation
Imagine we launch the application tomorrow.

You are the only person managing the platform.

Your account has access to the Platform Control Centre, where you can manage users, groups, reports, security and system settings.

The other three roles are already designed into the security architecture, but we don't activate staff-management functionality yet.

As the platform grows, perhaps you hire two people:

One person to handle user complaints.

Another person to handle technical support.

We then activate the relevant permissions and give them their respective accounts.

What this means:

Simpler V1 administration.

Less development work initially.

Fewer privileged accounts to protect.

Easier to maintain while the platform is small.

The architecture already supports future expansion.

Option B: Launch with all four platform roles available
Imagine we launch the application with a small team already in place.

You are the Platform Owner.

You also have:

One Platform Administrator.

One Trust & Safety Moderator.

One Support Agent.

The application includes a complete staff-management interface from the beginning.

You can invite staff, assign their roles, change permissions, deactivate their accounts and review their administrative activities.

Example: Platform staff management

You

Platform Owner

Full control
Staff member 1

Platform Administrator

Staff member 2

Trust & Safety Moderator

Staff member 3

Support Agent

What this means:

Complete administration functionality from launch.

Easier to bring people onto the platform-management team.

Clear separation of responsibilities immediately.

More development and testing before launch.

More privileged accounts to secure and monitor.

Importantly, Option B doesn't mean you must hire three people immediately. You could still be the only person initially.

3. My actual recommendation
I would choose Option A for V1, but build the architecture to support Option B from day one.

There's an important distinction:

We should design and implement all four permission levels, their security boundaries and their audit requirements immediately.

However, we don't need to spend additional V1 development time building a complete staff invitation and management interface before we actually need it.

That way, we're not cutting corners on security, and we're not building unnecessary administrative functionality before launch.

4. Your decision
Which approach should we adopt?


Option A — Staged administration

Build all four permission levels now, but initially operate with just the Platform Owner. Activate staff management when needed.


Option B — Complete administration from launch

Build the complete staff-management system, including invitations and role assignments, for V1.

Either approach will preserve the ability to grow into a much larger public platform.

Platform administration decision: Option A. Continue with the technical architecture and database planning.
1. Confirmed platform administration approach
Option A approved
We'll implement all four platform permission levels from the beginning:

Platform Owner

Platform Administrator

Trust & Safety Moderator

Support Agent

However, the V1 administration interface will initially focus on the Platform Owner.

This is a staged rollout, not a reduced security architecture. The database and permission system will already support the other three roles.

2. Final proposed technical architecture
After considering the features, security requirements, hosting approach and maintenance burden, I recommend keeping our original stack.

Prompt-free working architecture

Recommended
Next.js Logo PNG, AI, EPS, CDR, PDF, SVG - iconLogoVector
Next.js App Router + TypeScript

Frontend, application routing and server-side operations

Vercel: Qué es, cómo funciona y para qué sirve en Vibe Coding
Supabase

PostgreSQL, Auth, Storage, Realtime and database security

Tailwind CSS Logo PNG Vector (SVG) Free Download
Tailwind CSS + shadcn/ui

Responsive UI and reusable components

Experiences That Transform
Vercel

Application hosting and deployments

Microsoft to acquire GitHub - AfterDawn
GitHub

Version control, collaboration and CI/CD

The architecture will be a modular monolith.

That means the application runs as one coordinated product, but its internal business functions are separated into clearly defined modules.

We will not start with microservices. They would introduce unnecessary deployment, communication and monitoring complexity at this stage.

How the modules communicate
Next.js PWA

User interface, navigation and offline experience
Application service layer

Authentication-aware business operations and validation
Identity & access

Groups & memberships

Competition engine

Earnings Vault

Verification

Leaderboard engine

Challenges & rewards

Community & messaging

Analytics & exports

Platform administration

Supabase services

PostgreSQL, Auth, Storage and Realtime
External infrastructure

Hosting, email, currency rates, scheduled jobs and monitoring
Important technical principles
PostgreSQL is the source of truth. All official financial calculations, approval decisions and leaderboard postings originate from the backend.

The browser is not trusted. Users may interact with the application in their browser, but cannot decide their own permissions, approval outcomes or official earnings totals.

RLS is mandatory. Supabase Row Level Security will protect database records, while private Storage policies protect evidence files. Each exposed table will have explicit permissions and automated allow/deny tests. 

Supabase Docs
+1

Secrets stay on the server. Supabase publishable keys may be used in the browser with correct RLS policies. Secret and service-role keys must never be exposed to users. 

Supabase Docs

PWA implementation
Next.js supports application manifests, installation and web push, while the service worker and offline data layer will provide our chosen offline experience. We'll use IndexedDB for local drafts and an idempotent synchronisation process when connectivity returns. 

Next.js

For scheduled accountability reports and notifications, we'll use a scheduled-job adapter with a persistent database job queue, initially evaluating Vercel Cron against Supabase Cron. Supabase currently documents pg_cron scheduling and Edge Function invocation, while Vercel also supports scheduled functions. We'll make the final choice based on reliability, plan limits and operating cost. 

Supabase Docs
+2

3. How we'll structure the database
This is where the most important architectural work happens.

I want to avoid the mistake of creating one enormous table that tries to store users, groups, earnings, competitions and verification all together.

Instead, we'll use a relational database organised into business domains.

A key design decision is that the user, group, competition and earning are four separate entities.

For instance:

A user can belong to many groups.

A group can host many competitions.

A user can join many competitions.

An earning belongs to one user's Earnings Vault.

One earning can be submitted to several competitions.

Each competition receives its own verification and financial calculation record.

That structure is what makes your multi-group idea possible without creating duplicate user accounts or duplicate original earnings.

4. Database design: The main entities
Here is the database blueprint I recommend.

I'll use English table names so that the eventual schema is readable and maintainable.

A. Identity and access control
These tables manage accounts, profiles and permissions.

Table

Purpose

profiles

Public-facing user profile linked to Supabase Auth

user_preferences

Timezone, currency, privacy and notification preferences

platform_user_roles

Platform Owner, Administrator, Moderator and Support Agent

platform_audit_logs

Platform-level administrative actions

security_events

Suspicious login and account-protection events

push_subscriptions

Registered devices and notification endpoints

Supabase owns the actual authentication accounts and password storage. We will not create another password table.

B. Groups and memberships
These tables implement your multiple-friend-circle concept.

Table

Purpose

groups

Group identity, description, creator and visibility

group_memberships

Connect users to multiple groups

group_member_permissions

Extra permissions, including earnings-review permission

group_invitations

Invitation links and codes

group_join_requests

Requests to join public or restricted groups

group_visibility_settings

Public-facing information and visibility controls

Important: The group membership record will have a group-specific role. The platform role will be stored separately.

For example, the same person could be:

Owner of Group A.

Ordinary member of Group B.

Moderator of Group C.

A competitor in all three.

Every role can participate in competitions. Administrative authority and competition participation are separate concepts.

C. Competitions
Each competition exists inside a group, but its records are independent.

Table

Purpose

competitions

Competition name, dates, currency, timezone and lifecycle

competition_memberships

Participants who actively opt into a competition

competition_policy_versions

Historical versions of competition rules

competition_income_rules

Eligible and restricted income categories

competition_verification_policies

One- or two-approval settings

competition_visibility_settings

Leaderboard and income transparency preferences

competition_periods

Weekly, monthly and overall reporting periods

competition_period_results

Recorded winners and final standings

I particularly recommend competition_policy_versions.

Imagine a competition changes its visibility or verification requirements halfway through the year. We must know which rules applied when an earning was submitted and reviewed.

Historical decisions should not silently change because someone edited the current settings.

D. Earnings Vault and financial records
This is our most important database domain.

Table

Purpose

income_categories

Freelancing, business, investing, rental and other categories

vault_earnings

Main income activity recorded by a user

earning_receipts

Individual payments actually received

earning_expenses

Direct expenses, acquisition costs, fees and applicable losses

earning_evidence

Supporting documents and storage references

competition_submissions

Links an Earnings Vault record to a particular competition

submission_calculations

Net earnings and currency calculations for a competition

submission_reviews

Independent reviewer decisions

submission_status_history

Complete submission lifecycle

submission_appeals

Disputes and appeal submissions

exchange_rate_quotes

Historical exchange rates and their sources

submission_fx_conversions

Exact currency conversions applied

competition_ledger_entries

Approved earnings and subsequent financial adjustments

The separation between vault_earnings and competition_submissions is essential.

One original earning can be used in several competitions without creating several original financial records.

The most important relationship
One Earnings Vault record

GH₵1,200
One genuine earning event
Automatically selected competitions; user confirms allocation
Competition A

Approved
GH₵1,200
Separate review and ledger posting
Competition B

Pending
GH₵1,200
Separate review and ledger posting
Illustrative example. The same earning is counted once in each selected competition, but remains one personal earning.
This architecture also allows different competitions to have different base currencies and verification requirements.

Financial calculation design
I recommend storing amounts using PostgreSQL's precise NUMERIC data type rather than floating-point numbers.

Every receipt and expense preserves its original currency and transaction date.

For a normal eligible income activity, the calculation is:

Net Earnings
=
Eligible Receipts
−
Refunds
−
Eligible Costs
Net Earnings=Eligible Receipts−Refunds−Eligible Costs
Different source categories will have appropriate calculation rules.

Income type

Calculation treatment

Freelancing

Received payment less direct project costs

Business

Sales less stock costs, direct expenses and refunds

Investment trading

Realised gains less acquisition costs, realised losses and fees

Dividends

Amount actually received, less applicable direct fees

Rental

Rent received less qualifying direct rental costs

Gambling

Actual payouts less stakes, losses and fees

Competition prizes

Actual prize received less applicable direct entry costs

Asset sales

Proceeds less acquisition cost and selling expenses, subject to review

Unrealised investment gains, deposits and transfers will never be treated as generated earnings.

For investment and gambling records, we will require adequate transaction-period evidence so that withdrawals are not mistaken for profits.

Historical currency conversion
We will preserve the original earning and expense values.

For each selected competition, the system will calculate the eligible amount in that competition's base currency using the relevant historical exchange rates.

We will store:

Original amount and currency.

Actual transaction date.

Currency provider and rate source.

Exchange rate applied.

Converted amount.

Competition base currency.

Calculation-rule version.

This gives us reproducible historical results even if exchange rates change later.

E. Verification and financial integrity
Some of the verification functionality deserves its own separate tables even though it relates closely to the Earnings Vault.

The proposed review structure is:

submission_reviews: append-only records of reviewer actions.

submission_appeals: requests challenging review outcomes.

competition_ledger_entries: official financial postings and reversals.

platform_audit_logs: exceptional privileged interventions.

An earning enters the official financial ledger only after all required independent approvals.

For a two-approval competition, two different eligible reviewers must approve it.

The ledger must never be silently edited. Corrections will be recorded as compensating financial entries with reasons and references to the original posting.

That makes the leaderboard auditable instead of merely storing a changeable number.

F. Challenges, XP and rewards
Table

Purpose

challenges

Official, personal, community and head-to-head challenges

challenge_participants

People enrolled in challenges

challenge_progress_events

Progress updates

challenge_evidence

Supporting challenge evidence

challenge_reviews

Approval of manually reviewed achievements

xp_ledger_entries

Experience points earned or reversed

badges

Available achievement badges

user_badges

Badges awarded to users

level_definitions

Experience thresholds for levels

streak_records

Weekly participation streaks

rewards

Group-created digital and real-world rewards

reward_awards

Rewards assigned to winners

reward_fulfilment_events

Evidence and acknowledgement of delivery

XP will have its own ledger, separate from financial earnings. A user gaining 1,000 XP cannot gain an extra cedi on a financial leaderboard.

G. Community and messaging
Table

Purpose

posts

Group feeds, strategy posts and announcements

post_attachments

Images and shared resources

comments

Post conversations

reactions

Likes and other reactions

polls

Group polls

poll_options

Available voting choices

poll_votes

Member votes

bookmarks

Saved content

conversations

Group and private conversations

conversation_members

Conversation membership

messages

Message content and timestamps

message_attachments

Shared documents and images

message_reactions

Message reactions

message_read_cursors

Unread and read-message tracking

H. Notifications, exports and reporting
Table

Purpose

user_notifications

In-app notification records

notification_preferences

User communication preferences

notification_deliveries

Email and push delivery attempts

push_subscriptions

Registered notification devices

report_exports

Export requests and processing status

report_export_files

Generated Excel, CSV and PDF files

competition_period_results

Official weekly and monthly results

notification_outbox

Reliable pending notification events

Export files will be generated server-side using the requesting user's permissions. Temporary download links will expire.

I. Platform operations and data governance
Table

Purpose

moderation_reports

Reports of abuse, fraud and inappropriate content

moderation_actions

Warnings, restrictions and investigations

support_cases

User support requests

platform_audit_logs

Administrative action history

security_events

Important security incidents

deletion_requests

Account and data deletion requests

retention_jobs

Scheduled evidence-retention operations

background_jobs

Scheduled work and synchronisation tasks

background_job_attempts

Retry and failure history

idempotency_requests

Protection against duplicate operations

exchange_rate_quotes

Historical currency rates

Some entities may be combined or split during detailed SQL modelling. This is the logical database inventory, not yet a frozen migration script.

5. The most important database relationships
This is the overall relationship model we'll work towards.

Identity and social structure

User / Profile

Group memberships

Groups

Competition memberships

Competitions

Financial structure

User's Earnings Vault

Receipts

Expenses

Evidence

Competition submissions

Verification

Financial calculation

Competition financial ledger

Official source for earnings rankings
The diagram illustrates the main flow. The full database relationship diagram will additionally cover reviews, appeals, policies, rewards and audit history.

6. Database rules that must never be compromised
These will become architecture-level requirements.

Rule

Implementation

One account, many groups

Many-to-many group memberships

One group, many competitions

One-to-many competition relationship

Competition participation is optional

Separate competition membership

One earning, many competitions

Separate submission records

No repeated earning in one competition

Unique earning/competition constraint

No self-approval

Database-backed reviewer validation

Multiple approvals

Distinct reviewer records

Official earnings are immutable

Append-only financial ledger

Currency conversion is historical

Persisted conversion snapshots

Financial totals are precise

Decimal numeric fields

Private evidence stays private

Storage policies and access checks

Leaving a group preserves history

Historical records are not cascade-deleted

All users can compete

Competition access independent of administrative roles

A particularly important design choice: The financial ledger
I don't want to store a manually editable field such as:

users.total_earnings = 12000

That would be dangerous because someone or some malfunctioning process could simply alter the total.

Instead, official competition earnings will be derived from approved ledger transactions.

For example:

Ledger event

Amount

Approved earning

+GH₵1,200

Approved earning

+GH₵500

Correction

−GH₵100

Official total

GH₵1,600

Every correction will have an explanation and a reference to the original transaction.

We can cache leaderboard totals to make screens load quickly, but the underlying ledger remains authoritative.

7. Database constraints, indexes and performance
We need to think about what happens when the platform has hundreds, thousands or tens of thousands of members.

A database can be logically correct but still become slow if we fail to plan how its records will be searched.

Identifiers and data types
My recommendations:

Field

Recommended type

Record IDs

UUID

User IDs

UUID linked to Supabase Auth

Money amounts

NUMERIC(20,8)

Currency conversion rates

NUMERIC(24,12)

Timestamps

TIMESTAMPTZ

Competition timezone

IANA timezone string

Statuses

PostgreSQL enums or constrained values

Supporting metadata

JSONB where genuinely necessary

Money must never use floating-point storage. A small rounding error repeated across thousands of financial records could create incorrect rankings.

We will preserve the original transaction amounts and use explicit rounding rules when producing competition totals.

Important database indexes
These are some of the indexes I anticipate:

Table

Index purpose

group_memberships

Find a user's groups quickly

competitions

Find active competitions by group and date

competition_memberships

Find competitions a user has joined

vault_earnings

Retrieve a user's earnings by date

competition_submissions

Find pending verification records

submission_reviews

Find reviewer decisions

competition_ledger_entries

Calculate leaderboard totals

earning_evidence

Retrieve authorised evidence references

posts

Load group activity chronologically

messages

Retrieve conversation history

user_notifications

Load unread notifications

background_jobs

Find due and failed jobs

We'll also index the columns used in RLS policies, because access checks must remain efficient as the number of memberships grows.

Data deletion and historical integrity
We will not use automatic cascading deletion for important financial records.

For example, deleting a user profile must not accidentally delete:

Approved competition earnings.

Historical leaderboard results.

Verification decisions.

Financial adjustments.

Competition history.

Instead, account deletion will use a controlled process that anonymises or removes information according to our retention and legal requirements.

8. How we'll prevent database race conditions
This is a technical issue I particularly want our developers to understand.

Imagine two moderators open the same GH₵1,200 submission.

Both click Approve almost simultaneously.

We cannot allow the system to accidentally:

Record two approvals by the same person.

Post the earning twice.

Award XP twice.

Send duplicate notifications.

Increase the leaderboard twice.

We'll implement a transactional approval process.

Validate the reviewer

Confirm the reviewer is authorised, the submission belongs to the correct competition and the reviewer isn't the submitter.

Lock the submission

Prevent simultaneous operations from producing inconsistent results.

Record the review

Save the reviewer, decision, reason and timestamp.

Count distinct approvals

Only count eligible approvals from different people.

Post the financial entry

Once the required approvals are reached, create exactly one official ledger entry.

Queue notifications

Record notifications for delivery after the database transaction succeeds.

This will be implemented with PostgreSQL transactions, appropriate uniqueness constraints and idempotency checks.

We will apply the same pattern to offline synchronisation. A retry must not produce duplicate earnings or messages.

9. Proposed GitHub project structure
Now let's visualise how the actual repository will be organised.

I recommend a feature-based structure rather than one folder containing hundreds of unrelated components.

PROJECT/
│
├── docs/
│   ├── product/
│   ├── requirements/
│   ├── business-rules/
│   ├── architecture/
│   ├── database/
│   ├── security/
│   ├── design/
│   ├── pwa/
│   ├── testing/
│   └── deployment/
│
├── public/
│   ├── icons/
│   ├── branding/
│   ├── mascot/
│   └── images/
│
├── src/
│   ├── app/
│   │   ├── (public)/
│   │   ├── (auth)/
│   │   ├── (dashboard)/
│   │   ├── admin/
│   │   └── api/
│   │
│   ├── components/
│   │   ├── ui/
│   │   ├── layout/
│   │   └── shared/
│   │
│   ├── features/
│   │   ├── auth/
│   │   ├── groups/
│   │   ├── competitions/
│   │   ├── earnings-vault/
│   │   ├── verification/
│   │   ├── leaderboards/
│   │   ├── challenges/
│   │   ├── gamification/
│   │   ├── rewards/
│   │   ├── community/
│   │   ├── messaging/
│   │   ├── analytics/
│   │   ├── exports/
│   │   └── notifications/
│   │
│   ├── lib/
│   │   ├── supabase/
│   │   ├── permissions/
│   │   ├── security/
│   │   ├── currency/
│   │   ├── offline/
│   │   ├── synchronization/
│   │   ├── validation/
│   │   └── utilities/
│   │
│   └── types/
│
├── supabase/
│   ├── migrations/
│   ├── functions/
│   ├── tests/
│   └── seed.sql
│
├── tests/
│   ├── unit/
│   ├── integration/
│   ├── e2e/
│   ├── security/
│   └── pwa/
│
├── .github/
│   └── workflows/
│
├── README.md
├── package.json
└── ...
The idea is that every feature has a clear home.

For example, all of the Earnings Vault's user interfaces, validation, services and related functionality will be organised under its feature module. Database migrations remain separately controlled under supabase/migrations/.

This also means we can develop features in manageable stages without constantly changing unrelated parts of the application.

10. Development environments and quality assurance
We shouldn't develop directly on the live production application.

I recommend three separate environments.

Development

Build here
Local development, test data, database migrations and experimental features.
Staging

Test before release
A separate deployed environment for testing the real authentication, storage, PWA installation, notifications, permissions and complete user journeys.
Production

Live platform
Real users, competition groups, financial records, private evidence and live notifications.
Each environment will have its own Supabase project, credentials and configuration. Development and staging must never share production financial documents or user passwords.

Automated testing and deployment
Our GitHub CI/CD pipeline should run these checks before changes are allowed into production:

Test stage

What it verifies

Formatting and linting

Consistent, clean source code

Type checking

TypeScript correctness

Unit tests

Calculations, permissions and individual functions

Database tests

Constraints, transactions and relationships

RLS tests

Authorised and unauthorised access

Integration tests

Interactions between modules

End-to-end tests

Actual user journeys

Security tests

Authentication, permissions and evidence protection

PWA tests

Installation, caching and offline operation

Production build

Application can be deployed successfully

We will write specific financial tests for cases such as:

GH₵1,000 revenue with GH₵300 eligible expenses.

Multi-currency earnings.

Duplicate payment submissions.

Earnings allocated to three competitions.

Two reviewers approving one earning.

One reviewer attempting to approve their own earning.

A rejected earning attempting to enter the leaderboard.

An offline submission being synchronised twice.

An approved earning being reversed.

A user leaving a group while preserving their competition history.

No important financial functionality should be considered complete just because the interface looks correct. It must pass its underlying calculations, database and security tests.

Current implementation readiness
Architecture and database planning

Strong foundation
This represents planning progress, not implemented code.

Product structure and group model

Defined

Competition lifecycle and enrolment

Defined

Income eligibility and net earnings

Mostly defined

Evidence and verification

Mostly defined

PWA and offline architecture

Defined

Security and privacy

Mostly defined

Database relationships

Designed conceptually

Exact SQL schema and migrations

Not yet created

Visual identity and complete screen specifications

Outstanding

Implementation roadmap and acceptance criteria

Outstanding

The exact database schema, SQL migrations, permission policies and complete architecture documents will follow after we settle the remaining business rules.

11. Two additional implementation requirements
There are two things I want to make explicit in the technical blueprint.

Production email delivery: We will configure a custom SMTP provider for account verification, password recovery, invitations and notifications. Supabase's built-in email service is intended for testing and has restrictive sending limits, currently two emails per hour. 

Supabase Docs
+1

Account lockout: The proposed five consecutive incorrect password attempts will be an initial configuration for testing, not a permanently fixed rule. We'll tune it with progressive throttling, account protection and secure email recovery.

12. One important financial rule before we freeze the schema
You previously confirmed that all competition winnings can qualify as earned income.

I agree with that.

However, consider this situation:

Group A runs a monthly competition with a GH₵500 prize.

Someone wins the competition and receives the GH₵500 prize.

Should that money be allowed to increase their earnings leaderboard for the very same competition that awarded it?

My recommendation:

The prize is recorded in the Earnings Vault as a competition winning.

It can qualify for other competitions, subject to their rules.

It cannot increase the leaderboard of the competition that generated that particular prize.

The prize remains tracked separately in the Rewards System.

This prevents someone from winning a competition and then using its own prize to increase their earnings ranking in that same competition.

Do you agree with this rule?

After settling it, we'll continue with the remaining financial edge cases and work towards the complete database specification, including the actual entity relationship diagram and field-by-field table definitions.

i agree with your recommendation these are strong points
Excellent. That is now a confirmed financial-integrity rule.

1. Competition prize exclusion
Decision confirmed
We'll distinguish between the competition that generated a prize and other competitions in which the winner participates.

For example:

A member wins GH₵500 in Group A's annual competition.

Destination

Can the GH₵500 count?

Same annual competition

No

Another competition in Group A

Yes

A competition in Group B

Yes

Personal Earnings Vault

Recorded

The prize is recorded in the Earnings Vault as a competition-winning income event.

Its originating competition will be recorded permanently. The system will enforce the exclusion against that competition, even if someone tries to submit the prize manually.

This also means the Rewards System and Earnings Vault must communicate without mixing their financial records.

2. Remaining financial rules before freezing the database
We've made substantial progress, but there are a few important accounting situations we should resolve before finalising the schema.

I want to establish the following default rules.

A. When does an earning count?
I recommend that an earning becomes eligible on the date the money is actually received and settled.

Examples:

Situation

Recognition

Client promises GH₵1,000

Does not count yet

Client pays GH₵1,000

Counts when received

Client pays GH₵1,000 in two instalments

Each instalment counts when received

Someone receives a refundable deposit

Counts provisionally, subject to refund adjustments

Investment increases in value without being sold

Does not count

Investment is sold and profit realised

Counts after applicable costs

The submission date must never determine when the earning occurred.

B. Refunds and chargebacks
Suppose someone earns GH₵1,000, gets approved, and later refunds GH₵200.

The system must create a negative adjustment of GH₵200, preserve the original approval and recalculate the affected competition standings.

C. Expenses
Only costs directly attributable to generating the income should normally be deductible.

Examples include stock purchases, delivery, advertising, platform fees, trading fees and direct project costs.

Ordinary personal living expenses should not be deducted.

D. Multiple income sources
One person might earn from freelancing, investments, rental property and an online shop simultaneously.

We should calculate each source correctly and aggregate their eligible net results for the competition.

E. Cash earnings
We must support cash payments even when there isn't a digital transaction receipt.

However, cash submissions will need suitable alternative supporting evidence and manual review.

3. One important financial decision: How should losses affect the leaderboard?
Imagine this situation:

You have two independent income sources:

Freelance development generates GH₵2,000 net profit.

Investment trading produces a realised GH₵500 net loss.

Your overall additional financial gain is GH₵1,500.

Should the application reflect that?

I recommend counting verified realised losses from eligible activities when calculating overall net earnings. Otherwise, someone could report investment wins but conveniently ignore investment losses.

However, losses must be genuine, documented and attributable to eligible activities. Ordinary personal expenses, unrelated debts and unrealised investment declines cannot be deducted.

How should realised losses affect competition rankings?


A. Deduct verified realised losses from overall earnings (recommended).

All eligible income sources contribute to the participant's overall net result.


B. Keep losses within their respective income categories.

Investment losses affect investment results, business losses affect business results, and so forth. Categories are displayed separately.


C. Track losses for analytics only.

Only positive net earnings count towards the leaderboard.

My preference is A because the competition is ultimately about generating additional net wealth, not just reporting successful transactions.

Once we settle this, we'll move into the detailed database field definitions, the complete entity relationship diagram, financial calculation functions and the actual SQL migration plan.

We're getting very close to having the complete engineering blueprint.

Realised losses policy: overall. Continue with the financial schema and remaining business rules.
1. Realised losses: confirmed policy
Decision confirmed
We'll calculate overall competition performance using gains and losses across all eligible income activities.

For example:

Activity

Net result

Freelance development

+GH₵2,000

Online clothing business

+GH₵1,500

Investment trading

−GH₵500

Rental income

+GH₵800

Overall net earnings

GH₵3,800

The investment loss reduces the person's overall eligible earnings, even though it came from a different activity.

This means we need to support negative financial entries, not just positive income and expense records.

The new financial principle is:

The leaderboard measures the participant's verified net financial result from eligible activities, not merely the sum of successful transactions.

We will still prevent ordinary personal debts, unrelated spending and unrealised investment losses from being used to manipulate the competition.

2. Refined financial database architecture
I've refined the earlier database proposal to handle this properly.

Rather than making one table responsible for every financial situation, we'll separate activities, transactions, evidence, submissions and official competition postings.

A. The Earnings Vault structure
vault_activities

An underlying income-generating activity
Example: Freelance website development for a client

vault_transactions

Individual financial events linked to the activity
Income received

Direct expense

Refund or chargeback

Realised loss

earning_evidence

Supporting receipts, invoices, statements and other documents
competition_submissions

Selected transactions submitted to each competition
competition_ledger_entries

Verified financial results used by the leaderboard
This structure gives us flexibility.

For example, one freelance activity could have:

A GH₵500 advance.

A GH₵1,000 final payment.

GH₵100 in project expenses.

GH₵50 in payment processing fees.

Rather than representing all this as one manually entered GH₵1,350 number, we maintain the underlying financial events.

The official calculation can then be reconstructed and audited.

B. Proposed financial table fields
Here is the initial field-level design.

Table

Important fields

vault_activities

id, user_id, category_id, title, description, source_type, originating_competition_id, activity_status

vault_transactions

id, activity_id, transaction_type, amount, currency, transaction_date, settlement_status, related_transaction_id

earning_evidence

id, user_id, activity_id, transaction_id, storage_path, file_hash, evidence_type, uploaded_at

competition_submissions

id, competition_id, user_id, submission_status, submitted_at

submission_items

id, submission_id, vault_transaction_id

submission_calculations

id, submission_id, gross_amount, expenses, realised_losses, net_amount, base_currency, calculation_version

submission_reviews

id, submission_id, reviewer_id, decision, reason, reviewed_at

competition_ledger_entries

id, competition_id, user_id, submission_id, entry_type, signed_amount, currency, effective_date, reverses_entry_id

exchange_rate_quotes

id, from_currency, to_currency, rate, provider, rate_date, retrieved_at

This is a proposed schema, not final SQL. We'll establish foreign keys, uniqueness constraints, indexes, deletion behaviour and RLS policies before writing migrations.

Why the separate submission_items table?
Because a single earning may be submitted alongside several related expenses and receipts.

It also lets us prevent the same financial event from being counted twice in the same competition through a unique competition-and-transaction allocation rule.

One underlying financial event can legitimately participate in several different competitions, but not twice in the same competition.

C. Calculating the official result
The proposed calculation for a competition is:

Net Result
=
Eligible Receipts
−
Refunds
−
Direct Expenses
−
Realised Losses
Net Result=
​
  
Eligible Receipts
−Refunds
−Direct Expenses
−Realised Losses
​
 
There is one extra safeguard: a realised investment profit or loss should be calculated using its actual cost basis, proceeds and fees. We must not also deduct the original investment principal a second time as an expense.

Likewise, stock purchases must be allocated correctly against the related sales so the same business cost isn't deducted twice.

The database will preserve both the raw transactions and the calculated net result.

D. What happens when the result is negative?
I propose that the system supports genuine negative competition balances.

For example:

Participant

Verified net result

Alex

GH₵2,000

Brian

GH₵500

Chris

−GH₵200

Chris shouldn't have their verified loss hidden simply because the display would otherwise show zero.

The leaderboard can display the negative result privately or publicly according to the competition's visibility policy.

We'll also keep separate views for:

Positive earnings generated.

Realised losses.

Overall net result.

This gives users a clearer understanding of their financial performance.

3. Remaining financial business rules
I want these rules written into the database and application logic, not left as informal instructions.

A. When income is officially recognised
My proposed policy:

Situation

Treatment

Unpaid invoice

Not eligible

Payment promise

Not eligible

Cleared bank payment

Eligible

Settled Mobile Money payment

Eligible

Partial payment

Eligible for the portion received

Refundable security deposit

Not eligible while refundable

Non-refundable payment genuinely earned

Eligible

Client advance that must be returned if work is not delivered

Provisional until earned or no longer refundable

Investment profit not yet realised

Not eligible

Cash payment

Eligible with alternative evidence and manual verification

An earning will therefore have several important dates:

Activity date: When the work or business activity took place.

Transaction date: When payment or an expense occurred.

Settlement date: When funds became available.

Submission date: When the user entered the record.

Approval date: When the reviewer approved it.

We will never confuse these dates.

B. Partial payments
Imagine a client agrees to pay GH₵2,000 for a website.

They pay:

GH₵500 on Monday.

GH₵750 on Wednesday.

GH₵750 the following Friday.

The system records three actual payment events under one underlying activity.

This allows the weekly leaderboard to reflect actual money received rather than the total value of an unpaid contract.

C. Expenses incurred before a competition
This is an important one.

Suppose someone purchases GH₵1,000 worth of clothing inventory in December 2026, then sells those products during January 2027 for GH₵1,500.

I propose that the inventory cost still be deducted from the January earnings.

Otherwise, participants could start a competition using previously purchased stock and claim the entire sale amount as profit.

We'll support:

Costs linked directly to particular earning activities.

Inventory cost allocation when products are sold.

Proportionate allocation for expenses supporting multiple sales.

Investment acquisition cost and realised trading losses.

Direct rental expenses.

Business refunds and chargebacks.

An expense must not be deducted more than once.

D. Cash transactions
Cash must not be automatically excluded.

A participant may provide:

A signed receipt.

An invoice marked as paid.

A customer acknowledgement.

A contract or service completion record.

Another credible form of supporting documentation.

Cash transactions will receive manual verification. A cash withdrawal from someone's bank account alone will not establish that the person earned money.

E. Asset sales and inheritance
Both remain subject to additional review.

For an ordinary asset sale, we'll capture:

The asset description.

Original acquisition cost where known.

Sale proceeds.

Selling expenses.

Evidence of ownership.

Evidence of the transaction.

For an inherited asset, we'll additionally record its inheritance status and relevant acquisition or valuation information.

The reviewer determines eligibility and the appropriate financial basis under the competition's approved rules.

F. Refunds and chargebacks
A refund must create a negative financial adjustment linked to the original receipt.

It must never erase the original transaction.

For example:

Event

Amount

Original approved payment

+GH₵1,000

Subsequent refund

−GH₵200

Revised net contribution

GH₵800

This also means an already-approved leaderboard can change when genuine financial circumstances change. The change must be visible in the history.

4. An additional anti-manipulation rule
I recommend one more protection.

When a user submits income from an activity, they cannot selectively include its positive receipts while hiding its related expenses or realised losses.

For example:

Someone generates GH₵2,000 from an online shop and has GH₵800 in direct stock costs.

They must submit the associated financial information together.

They cannot submit GH₵2,000 to the competition while keeping the GH₵800 expense out of the calculation.

Where expenses are shared across multiple sales, the system will use a documented allocation method.

This is essential if we're serious about measuring net earnings.

5. One remaining decision: How should later refunds affect historical winners?
Consider this scenario:

A participant earns GH₵1,000 in Week 1 and wins the weekly competition.

In Week 3, the customer receives a GH₵300 refund.

How should the application handle that?


A. Correct the original week (recommended).

Week 1 is recalculated from GH₵1,000 to GH₵700. If the winner changes, the historical result is amended and an updated announcement is issued.


B. Deduct it in Week 3.

Week 1 remains unchanged, while Week 3 records a negative GH₵300 adjustment.


C. Configurable by competition.

The competition creator determines how refunds and later financial corrections affect historical rankings.

My recommendation is A. A refund directly reverses part of an earlier earning, so the original financial period should be corrected. The system will preserve both the original transaction date and the actual refund date, and historical results will be marked as amended rather than silently overwritten.

Once we've settled this, we'll have a much stronger foundation for the detailed database schema and the final product requirements document.

Historical refund treatment: retroactive. Continue completing the financial schema and business rules.
Excellent. Retroactive refund treatment is now a confirmed financial-integrity rule.

This is especially important because our competitions can have weekly, monthly and annual leaderboards running simultaneously.

1. Final refund and correction architecture
Consider this example:

A participant receives GH₵1,000 in Week 1. The submission is verified and approved. In Week 3, they refund GH₵300 to the customer.

The system will handle this as follows:

Original transaction

Week 1 approved earning

+GH₵1,000
Later refund

Week 3 refund

−GH₵300
Corrected Week 1 result

Revised net contribution

GH₵700
Historical result amended
What happens technically?
The refund is recorded with its actual refund date.

It references the original payment transaction.

The original earning period receives the correction.

All affected competition leaderboards are recalculated.

Previous rankings remain in the historical audit trail.

Updated standings and winner announcements are issued when necessary.

If the same original payment was submitted to three competitions, the refund adjustment will propagate to all three relevant competition records.

For multi-currency submissions, the reversed portion will use the original conversion snapshot where the refund is in the original payment currency. This prevents exchange-rate fluctuations from changing the historical value of the refunded amount.

We will never overwrite the original earning or silently rewrite a previous leaderboard.

If a previously awarded prize is affected, the competition will show that the result was amended. The prize will require a separate fulfilment review rather than automatically reversing a payment outside the application.

2. Final financial schema refinement
I want to simplify and strengthen our earlier database proposal.

We'll use the following structure as the foundation for the final SQL design.

Database entity

Responsibility

vault_activities

The underlying income-generating activity

vault_transactions

Individual payments, expenses, refunds and realised gains/losses

transaction_allocations

Links shared costs to the income they support

evidence_documents

Uploaded supporting documents

evidence_links

Connects evidence to relevant financial records

competition_submissions

Earnings submitted to individual competitions

submission_items

Individual financial transactions included in a submission

submission_calculations

Auditable net calculations and conversion snapshots

submission_reviews

Independent verification decisions

submission_appeals

Disputes and appeals

competition_ledger_entries

Official approved financial contributions and adjustments

leaderboard_revisions

Historical leaderboard versions and amendments

exchange_rate_quotes

Historical currency rates

Important refinements
First: All financial events will be stored as positive amounts with a transaction type determining their accounting direction. For example, a refund of GH₵300 is stored as 300 with the type REFUND, rather than allowing arbitrary negative values to be entered.

Second: Expenses shared across several income-generating activities will use transaction_allocations, preventing the same cost from being deducted repeatedly.

Third: A submission can contain multiple financial transactions. Partial payments, shared project expenses and related refunds can therefore be reconstructed properly.

Fourth: We will version the calculation rules. If we ever improve the calculation engine, previous competition results will remain explainable under the rules that applied at the time.

Fifth: Negative verified results are supported. A participant is not automatically shown as having zero earnings just because their eligible financial activities produced an overall loss.

3. The official financial rules
We'll now consolidate the rules into one coherent policy that the application can enforce.

A. Income recognition
Rule

Application behaviour

Actual receipt

Counts when funds are received and available

Unpaid invoices

Excluded until payment

Partial payments

Each settled instalment counts separately

Refundable deposits

Excluded while refundable

Earned non-refundable advances

Eligible when genuinely earned

Cash income

Eligible with alternative evidence

Unsettled payment promises

Excluded

Money transfers

Excluded unless there is a separately verified eligible earning event

B. Eligible income categories
The global platform will recognise the following categories by default:

Category

Financial treatment

Freelancing

Payments less direct costs

Business

Sales less allocated costs and refunds

Independent contracts

Settled payments less direct costs

Investments

Realised profit or loss

Dividends and interest

Actually received

Rental income

Rent less direct eligible expenses

Competition prizes

Recorded separately, with originating competition excluded

Gambling and betting

Complete verified payouts less stakes and losses

Affiliate marketing

Settled commissions less direct costs

Royalties

Received royalties less direct costs

Asset sales

Manually reviewed net proceeds or losses

Inherited assets

Generated income or approved asset sales

Other income

Requires explanation and additional review

Groups may choose stricter category rules, but cannot make prohibited sources such as salaries or loans eligible just by changing a group setting. Applicable legal restrictions will also take precedence.

C. Ineligible financial sources
These will remain excluded:

Salary and wages.

Employment overtime and employment bonuses.

Employment allowances.

Gifts and pocket money.

Loans and borrowed funds.

Personal transfers.

Reimbursements.

Unpaid invoices.

Unrealised investment gains.

Withdrawals of deposited investment capital.

Inheritance received as a transfer.

D. Expense allocation
This needs careful accounting so someone cannot deduct the same expense twice.

Our rules will be:

Inventory costs: Deduct the cost of products when the corresponding products are sold, even when the inventory was purchased before the competition began.

Project expenses: Direct costs associated with delivering a paid project are deducted from that project's eligible income.

Shared costs: Advertising, delivery and other costs supporting several sales must be allocated using a documented and consistent method.

Personal expenses: Rent for someone's personal home, food, entertainment and unrelated personal expenditure do not become business expenses simply because someone earns money.

Investment expenses: Acquisition costs, trading fees and realised losses are reflected in investment calculations without double-counting the original capital.

E. Special financial treatment
Rental income: The participant must demonstrate a legitimate financial or operational relationship with the rental activity. For jointly owned properties, only the participant's attributable share counts.

Asset sales: Case-by-case review establishes acquisition value, sale proceeds and legitimate selling costs.

Gambling: We require complete supporting activity records rather than selectively accepting winning transactions and ignoring losing stakes.

Inheritance: Inheritance itself is excluded, while subsequently generated income can qualify. Asset sales require additional review.

Competition prizes: Eligible for other competitions, never for the competition that generated the prize.

4. Technical safeguards around financial calculations
I want these calculations to be implemented through controlled backend functions rather than scattered across frontend components.

The proposed core functions are:

Function

Responsibility

validate_earning_activity

Validates source and eligibility

validate_financial_transaction

Checks payment, expense and refund records

allocate_activity_expenses

Allocates shared expenses without duplication

calculate_activity_net_result

Calculates the financial result of an activity

convert_transaction_currency

Applies the historical exchange-rate snapshot

create_competition_submission

Creates the competition-specific submission

evaluate_submission_eligibility

Checks competition rules

approve_competition_submission

Records valid independent approvals

post_competition_ledger_entry

Creates an official financial posting

reverse_financial_entry

Records corrections and refunds

recalculate_leaderboard

Rebuilds affected historical standings

publish_leaderboard_revision

Publishes amended standings

All these operations must be safe to retry. Every financial posting should be protected against duplicate execution.

Leaderboard calculations
The leaderboard will calculate:

Participant Net Result
=
∑
Approved Eligible Financial Entries
Participant Net Result=∑Approved Eligible Financial Entries
Each entry will be assigned to the correct effective competition period.

For historical refunds, that means a Week 3 refund may change the Week 1 total.

We will also keep these separate statistics:

Total positive eligible earnings.

Total eligible expenses and losses.

Overall net result.

Pending earnings.

Rejected earnings.

Disputed earnings.

This will give participants a more honest picture of their progress.

Winner determination
The initial ranking rule will be:

Highest official net result ranks first.

Negative results are permitted.

Only verified ledger entries contribute.

Pending submissions do not contribute to official standings.

Historical amendments are recorded as new leaderboard revisions.

We still need to establish tie-breaking rules, which we'll deal with separately.

5. One financial rule still needs your decision: Taxes
We have agreed that the leaderboard measures net earnings after direct costs and realised losses.

However, there is a distinction between business expenses and taxes.

Imagine someone completes a freelance project:

Item

Amount

Client payment

GH₵2,000

Direct project expenses

−GH₵300

Personal income tax

GH₵200

Remaining amount

GH₵1,500

Should the leaderboard count GH₵1,700 or GH₵1,500?

My recommendation is GH₵1,700.

The reasoning is that personal income taxes differ between countries and individuals. Including them could make two people who performed the same work appear to have generated different amounts of income simply because of their tax circumstances.

However, VAT or sales tax collected on behalf of the government should not be treated as the business's revenue in the first place.

How should tax affect the official earnings leaderboard?


A. Before personal income tax (recommended)

Deduct direct earning costs and realised losses, but do not deduct personal income tax.


B. After all taxes

Deduct both direct earning costs and applicable income taxes.


C. Track both figures

Display pre-tax and after-tax net earnings, with one selected as the official competition measure.

6. Where we stand with the financial architecture
We now have a strong foundation for the Earnings Vault, transaction records, competition allocation, verification, historical refunds, currency conversion and financial ledgers.

The remaining details before freezing the financial schema include:

Area

Status

Earnings Vault ownership

Defined

Eligible income categories

Defined

Excluded income categories

Defined

Net earnings calculations

Defined

Realised losses

Defined

Partial payments

Defined

Expense allocations

Defined in principle

Historical refunds

Defined

Multi-currency handling

Defined

Evidence and independent verification

Defined

Competition prize exclusion

Defined

Tax treatment

Awaiting your decision

Tie-breaking rules

Awaiting definition

Exact SQL schema

Next stage

Entity Relationship Diagram

Next stage

Database migrations and RLS policies

Next stage

We're approaching an important milestone: moving from product planning into a complete, implementable engineering specification.

I don't want to rush that transition. The database is the foundation of this entire platform, so getting these financial rules right now will save us considerable trouble later.

Tax treatment decision: pre_tax. Continue finalising the financial database schema, leaderboard rules and remaining product requirements.
1. Tax treatment: officially confirmed
Decision confirmed
Our official competition metric will be pre-personal-tax net earnings.

This means:

Direct earning-related costs are deducted.

Verified realised losses are deducted.

Refunds and chargebacks are deducted.

Personal income tax is not deducted.

VAT or sales tax collected on behalf of government is excluded from business revenue.

Taxes that are genuinely part of an eligible business operating cost will require appropriate classification rather than being automatically treated as personal income tax.

This will be consistent across all competition groups, although groups can impose stricter eligibility requirements where appropriate.

2. Financial database schema: refined design
I want to make one important improvement to our earlier proposal.

We'll distinguish between three things:

Financial activities: The business, investment, freelance project or other activity through which money is generated.

Financial transactions: The actual money received, expenses incurred, refunds issued and realised gains or losses.

Competition postings: The verified financial results that appear in individual competition leaderboards.

This separation prevents the application from confusing a business activity with the money generated by that activity.

A. Final logical financial tables
Here is the proposed core schema.

Table

Responsibility

Key relationships

vault_activities

Underlying income-generating activities

User, income category

vault_transactions

Financial events and their amounts

Activity, original transaction

transaction_allocations

Allocation of shared expenses

Transaction, activity

evidence_documents

Private uploaded evidence

User, storage object

evidence_links

Evidence attached to relevant records

Evidence, activity, transaction or review

competition_submissions

Submission batches

User, competition

submission_items

Financial events included in submissions

Submission, transaction

submission_calculations

Verified financial calculation snapshots

Submission item, FX quote

submission_reviews

Independent verification decisions

Submission, reviewer

submission_appeals

Disputes and appeals

Submission, appellant

exchange_rate_quotes

Historical currency rates

Source and currency pair

competition_ledger_entries

Official financial entries

Competition, participant, submission item

leaderboard_revisions

Historical ranking changes

Competition and reporting period

I would also add a dedicated investment_realizations table in V1 if we want structured investment trading support. It can record the acquisition cost, disposal proceeds, fees and realised profit or loss rather than expecting every participant to calculate investment results manually.

For gambling, a similar activity-level reporting record will support complete stake, payout, loss and fee reconciliation. Selective submission of winning slips will not be sufficient evidence of net winnings.

B. Proposed core fields
The following is the more detailed field-level specification.

vault_activities

Field

Type / purpose

id

UUID primary key

user_id

Owner

category_id

Income category

title

Activity name

description

Activity details

source_type

Business, freelance, investment, rental, etc.

originating_competition_id

Source competition for prize winnings, where applicable

activity_status

Active, completed or closed

created_at

Creation timestamp

updated_at

Last update

vault_transactions

Field

Type / purpose

id

UUID primary key

activity_id

Related activity

transaction_type

Receipt, expense, refund, realised gain or realised loss

amount

NUMERIC(20,8)

currency_code

Original currency

transaction_at

Actual transaction timestamp

settled_at

Settlement timestamp

related_transaction_id

Original transaction for reversals/refunds

description

Financial event explanation

status

Draft, submitted, verified or rejected

created_at

Record creation timestamp

Financial amounts will be stored as positive magnitudes, with the transaction type determining the accounting direction. That prevents inconsistent handling of arbitrary positive and negative values.

competition_submissions

Field

Type / purpose

id

UUID primary key

competition_id

Destination competition

user_id

Submitting participant

submission_status

Submission lifecycle

submitted_at

Submission timestamp

policy_version_id

Applicable competition rules

created_at

Record creation

submission_calculations

Field

Type / purpose

id

UUID primary key

submission_item_id

Financial event being calculated

gross_amount

Eligible gross amount

refund_amount

Related refunds

expense_amount

Direct allocated costs

realised_loss_amount

Verified realised losses

net_amount

Calculated competition contribution

base_currency

Competition currency

exchange_rate_id

Historical conversion reference

calculation_version

Calculation-rule version

calculated_at

Calculation timestamp

competition_ledger_entries

Field

Type / purpose

id

UUID primary key

competition_id

Competition

user_id

Participant

submission_item_id

Source financial item

entry_type

Earning, expense, refund, reversal or adjustment

signed_amount

Signed contribution in base currency

effective_at

Date determining competition period

posted_at

Actual posting timestamp

reverses_entry_id

Original ledger record being reversed

created_at

Creation timestamp

We'll enforce unique constraints so that one financial event cannot be counted twice within the same competition.

The ledger will be append-only through normal application operations. Corrections create compensating entries instead of rewriting existing financial history.

C. Related database constraints
These are requirements I want enforced at database level wherever possible.

Constraint

Purpose

Unique competition_id + transaction_id

Prevent duplicate financial allocations

Unique reviewer per submission

Prevent duplicate approvals by one person

Reviewer cannot equal submitter

Enforce independent review

Approval count cannot exceed eligible reviewers

Maintain valid approval history

Refund cannot exceed refundable original amount

Prevent excessive adjustments

Expense allocation cannot exceed 100%

Prevent duplicated cost deductions

Originating prize competition cannot receive its own prize

Prevent circular competition earnings

Currency must exist in supported currency list

Prevent invalid monetary records

Submission must belong to an enrolled participant

Prevent unauthorised competition claims

Ledger entry must reference a valid source event

Maintain financial traceability

A rejected submission can be corrected and resubmitted, but it must retain its original history. We will use submission revisions rather than create an opportunity to count the same financial event twice.

3. Entity Relationship Diagram
This is the central financial relationship we will implement in PostgreSQL.

PROFILES
VAULT_ACTIVITIES
INCOME_CATEGORIES
VAULT_TRANSACTIONS
EVIDENCE_LINKS
EVIDENCE_DOCUMENTS
TRANSACTION_ALLOCATIONS
GROUPS
COMPETITIONS
COMPETITION_MEMBERSHIPS
COMPETITION_SUBMISSIONS
SUBMISSION_ITEMS
SUBMISSION_CALCULATIONS
EXCHANGE_RATE_QUOTES
SUBMISSION_REVIEWS
SUBMISSION_APPEALS
COMPETITION_LEDGER_ENTRIES
LEADERBOARD_REVISIONS
owns
categorises
contains
supports
attached_to
allocates
receives_cost
hosts
has
joins
receives
submits
contains
included_in
calculated_as
converts
reviewed
reviews
challenged
posts
records
earns
affects
This diagram gives us the main financial relationships. The full ERD will also include account security, group roles, messaging, notifications, challenges, rewards, reporting, platform administration and retention.

D. Currency and accounting precision
There is one implementation refinement I want to establish.

Different currencies have different minor units. For example, some currencies use two decimal places, others use zero or three.

Therefore:

Original amounts will use NUMERIC(20,8).

Exchange rates will retain sufficient precision.

Currency metadata will include ISO 4217 currency code and minor-unit precision.

Converted calculations will retain high precision internally.

Official posted amounts will be rounded according to the base currency's minor units.

Rounding will happen consistently at the transaction-posting stage.

The applied exchange rate and rounded result will be preserved.

This is preferable to assuming every currency uses two decimal places.

4. Final leaderboard rules
Now let's define the exact rules that determine who wins.

The financial leaderboard must be independent of:

XP.

Badges.

Levels.

Social activity.

Number of posts.

Number of challenges completed.

Those are engagement measures, not earnings.

A. The three official leaderboard periods
Leaderboard

Calculation

Weekly

Net result from Monday to Sunday

Monthly

Net result from the first to the last day of the calendar month

Overall

Cumulative net result across the competition

All periods use the competition's timezone.

For example, a competition configured to Africa/Accra will calculate its reporting boundaries using that timezone, rather than each participant's device clock.

B. Ranking calculation
For every participant:

Rankable Total
=
∑
Approved Ledger Contributions
Rankable Total=∑Approved Ledger Contributions
Only verified and posted entries contribute.

This includes:

Approved income.

Allocated direct expenses.

Verified realised losses.

Refund adjustments.

Reversals and approved corrections.

Pending, rejected and disputed submissions are excluded until appropriately resolved.

C. Negative results
Negative balances remain visible according to the competition's transparency settings.

For example:

Participant

Net earnings

Position

Alex

GH₵4,000

1

Brian

GH₵2,500

2

Chris

GH₵0

3

David

−GH₵300

4

The platform must not automatically convert David's loss to zero.

D. Historical amendments
When a refund or approved correction affects an earlier period:

The original ledger entry stays intact.

A corresponding adjustment is recorded.

The affected weekly, monthly and overall totals are recalculated.

A new leaderboard revision is created.

Previous standings can still be viewed.

Members are notified if the amendment changes a winner or ranking.

The system will distinguish between the original result, amended result and current official result.

E. Provisional and final winners
I propose two states:

Provisional winner

Pending finalisation
Rankings are calculated from currently approved entries, while eligible submissions are still awaiting review.
Final winner

Official result
The relevant reporting period has been finalised after its verification process.
A period can be officially finalised once its eligible submissions have been resolved according to the competition's review rules. Later refunds and corrections can still produce a formally amended historical result.

This is a better system than pretending everything is final immediately after Sunday midnight.

F. Weekly reporting
Our previously confirmed schedule remains:

Event

Timing

Weekly period begins

Monday, 12:00 AM

Weekly period ends

Sunday, 11:59 PM

Submission deadline

Sunday, 11:59 PM

Initial accountability report

Monday

Verification

Continues after submission deadline

Final winner announcement

After eligible reviews are resolved

The Monday report will clearly identify provisional standings where necessary.

G. Tied winners
I recommend that equal official net results produce a shared ranking.

For example:

Participant

Result

Rank

Alex

GH₵5,000

1

Brian

GH₵5,000

1

Chris

GH₵3,000

3

If the group has a single physical reward, its competition terms should specify a tie-resolution arrangement before the competition starts, such as sharing the reward or agreeing on an alternative.

The system must not invent a tie-breaker after seeing the results.

5. Additional competition rules
There are several situations the competition engine needs to handle reliably.

A. Competition dates and timezone
Each competition has its own timezone.

The timezone is selected when the competition is created.

I recommend freezing it once the competition starts.

Changes after launch require an auditable amendment.

Weekly periods are Monday to Sunday.

Monthly periods follow calendar months.

Annual and custom competitions follow their configured start and end dates.

This prevents someone changing a timezone halfway through a competition to manipulate reporting periods.

B. Joining and leaving competitions
Event

System behaviour

User joins group

Does not automatically join competitions

User joins competition

Becomes an eligible participant

User leaves competition

No new earnings are allocated after departure

User leaves group

Historical competition records remain

User is removed

Access is revoked, historical results retained

Competition ends

New ordinary submissions stop

Competition is archived

Historical results remain accessible according to permissions

Previously approved earnings remain part of the historical competition result even when a participant leaves.

C. Competition closing process
We should distinguish the competition's earning period from its verification period.

For example, an annual competition could stop accepting new earning events on December 31, but still have submissions awaiting verification.

I propose:

Competition enters CLOSING.

Existing eligible submissions remain reviewable.

New ordinary submissions are blocked.

Pending verification is completed.

Final leaderboard is calculated.

Winners and awards are published.

Competition becomes COMPLETED.

Its history is retained after archiving.

Refunds and legitimate financial corrections remain possible after completion and create new historical revisions.

D. Rules and versioning
We must ensure that a competition cannot change its rules retroactively to benefit one participant.

Every competition will have versioned settings, including:

Eligible income categories.

Expense treatment.

Verification requirements.

Submission deadlines.

Currency and conversion method.

Leaderboard visibility.

Competition duration.

Tie and prize conditions.

A rules amendment must be recorded with who changed it, when it changed and whether the existing participants were notified.

6. Remaining financial-policy safeguards
There are a few additional edge cases I want covered in V1.

Situation

Proposed handling

Multiple people own a business

Only the participant's attributable profit share counts

Multiple people own rental property

Only the participant's attributable income share counts

A friend lends business capital

Loan principal is excluded

A participant uses borrowed money to invest

Borrowed capital is not earnings; investment gains and losses are assessed separately

A payment is reversed by a bank

Corresponding earning is reversed

A client pays in foreign currency

Convert using stored historical rate

An expense supports multiple activities

Allocate using documented proportions

A transaction appears in multiple submissions

Block duplicate allocation within the same competition

A person receives a salary and freelance payment from the same employer

Employment-related payments remain excluded; independently sourced work requires careful review

For jointly owned businesses, we should require evidence of the participant's profit share rather than counting the entire business's revenue.

For example, if a business generates GH₵10,000 net profit and the participant owns a verified 40% share, the maximum attributable amount is GH₵4,000, subject to the applicable rules and evidence.

7. Remaining product requirements
Beyond the financial system, these are the requirements I want included in the final PRD.

Product area

Final V1 requirement

Multi-group accounts

One user can join unlimited groups

Public communities

Discoverable or private groups

Multiple competitions

Independent competitions within a group

Competition participation

Opt-in enrolment

Earnings Vault

Central personal financial record

Automatic allocation

Select eligible competitions automatically, with user control

Financial verification

One or two independent approvals

Group leaderboards

Weekly, monthly and overall

Currency support

Multiple currencies and historical conversion

Challenges

Official, personal, proposed and head-to-head

Gamification

XP, levels, badges, achievements and streaks

Rewards

Digital and real-world reward tracking

Community

Activity feeds, strategies, comments and polls

Messaging

Group and individual conversations

Notifications

In-app, email and supported push

Analytics

Personal, group and competition reports

Exports

Filtered Excel, CSV and PDF

PWA

Installable with offline support

Security

Supabase Auth, RLS, private evidence and audit history

Administration

Platform Owner initially, with four role levels supported

Account recovery

Secure email-based password reset

Data retention

24-month evidence retention policy

Platform safety

Reporting, moderation and abuse prevention

8. Non-functional requirements
These requirements determine whether the application is actually good to use, not just whether its features work.

Requirement

V1 target

Responsive design

Mobile-first, tablet and desktop

Accessibility

Aim for WCAG 2.2 AA

Performance

Fast initial loading and efficient navigation

Security

Server-side validation, RLS and private storage

Reliability

Graceful handling of service failures

Offline support

Previously synchronised information and queued drafts

Scalability

Modular architecture and indexed database

Maintainability

TypeScript, feature modules and documented code

Recoverability

Tested database and storage backups

Data integrity

Transactional financial processing

Browser support

Current mainstream browsers where PWA features are supported

Internationalisation

Multiple currencies and timezones

I also want proper user experience details included:

Skeleton loading screens.

Branded loading animations.

Toast notifications.

Empty states with helpful actions.

Search, filtering and sorting.

Confirmation dialogs for destructive operations.

Clear error messages.

Accessible forms and keyboard navigation.

Mobile-friendly navigation.

Smooth but restrained animations.

Graceful offline and synchronisation indicators.

These should be consistently implemented across the application.

9. Requirements that are still open
We're close to completing the foundational blueprint, but I don't want to call the database final before every significant business rule is established.

Financial and competition decisions

Tie-breaking rules

Awaiting decision
Late submission policy

Awaiting decision
Reviewer deadlines and finalisation window

Awaiting decision
Minimum evidence requirements per income category

Awaiting detailed specification
Currency provider and fallback rates

Awaiting technical selection
Evidence retention for unsubmitted vault records

Awaiting decision
Product design and implementation

Application name and branding

Not selected
Logo and mascot

Not designed
Full page-by-page UI specification

Not completed
SQL migrations and complete RLS policies

Not implemented
Sprint plan and acceptance criteria

Not completed
10. Let's settle the tie-breaking policy
We've established that the financial leaderboard ranks people by verified net earnings.

Now imagine Alex and Brian both finish an annual competition with exactly GH₵10,000 in verified net earnings.

Who should win?

My recommendation is:

Both receive first place.

Both are recognised as joint champions.

If there's a prize, the competition creator must specify before launch whether it will be shared or governed by an agreed tie-breaking method.

No tie-breaking method can be introduced retrospectively.

This keeps the competition fair and prevents us from inventing arbitrary conditions after people have competed.

How should we handle tied financial results?


Shared winners (recommended)

Equal net earnings mean equal ranking and joint recognition.


Predetermined tie-breaker

Each competition must specify a tie-breaking method before it starts.


Configurable per competition

The creator chooses shared winners or a predetermined tie-breaker.

Once this is decided, we'll continue through the remaining operational rules. Then we can bring everything together into the actual docs/ repository blueprint: the PRD, architecture, complete ERD, database dictionary, business rules, security requirements, screen specifications, testing plan and phased development roadmap.

We're not just planning a leaderboard anymore. We're designing an entire financial competition and accountability platform.

Leaderboard tie-breaking policy: shared. Continue completing the product blueprint.
Excellent. Shared winners will be the official tie-breaking policy.

Decision confirmed
1. Final leaderboard tie rules
When two or more participants have exactly the same verified net earnings:

They receive the same ranking.

They are all recognised as joint winners.

They receive the applicable digital recognition.

The system does not arbitrarily select one person as the winner.

Any physical or monetary prize must have its sharing or alternative arrangements documented before the competition begins.

We'll use standard competition ranking.

For example:

Participant

Net earnings

Position

Alex

GH₵10,000

1st

Brian

GH₵10,000

1st

Chris

GH₵8,000

3rd

David

GH₵5,000

4th

This applies to weekly, monthly and overall leaderboards.

2. Completing the competition operating rules
We've designed the competition engine, but now we need to specify exactly how it operates in real-world situations.

I want to establish five operational policies.

Area

What we need to establish

Late submissions

Whether earnings can be submitted after the deadline

Verification deadlines

How quickly reviewers should act

Evidence requirements

What proof each income category needs

Exchange-rate provider

How currencies are converted reliably

Vault retention

What happens to personal records that aren't submitted to competitions

Let's address them systematically.

3. Late submission policy
Consider this situation:

Someone receives GH₵1,000 on Saturday, but forgets to submit it by Sunday at 11:59 PM.

They remember on Tuesday.

The money was genuinely received during the competition week, but the submission deadline has passed.

We need to distinguish between:

An earning that genuinely occurred during the competition period.

An earning that occurred outside the competition period.

A submission that arrived after the deadline.

My recommendation is a 48-hour grace period after the weekly deadline.

Here's how it would work:

Example weekly submission calendar

Monday – Sunday

Normal earning and submission period.

Sunday, 11:59 PM

Normal submission deadline.

Monday – Tuesday, 11:59 PM

Grace period. Late submissions are accepted but visibly marked as late.

After Tuesday, 11:59 PM

Ordinary submissions for that week are closed, subject to exceptional appeals and documented administrative decisions.

Late submissions would still:

Require full evidence.

Undergo normal verification.

Be checked against their actual earning dates.

Be excluded from automatic approval.

Appear in the relevant historical week if approved.

Generate a leaderboard revision if the results change.

This gives people some flexibility without removing accountability.

My recommendation: Make 48 hours the default, but allow competition creators to disable the grace period or choose a different permitted window.

This keeps accountability consistent while giving groups some flexibility.

Would you approve this 48-hour grace period as the default late-submission policy?

After that, we'll define reviewer deadlines and final winner confirmation, then build the evidence-requirements matrix for each income category.