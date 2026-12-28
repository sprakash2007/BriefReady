# BriefReady

[Open BriefReady](https://briefready-webnex.onrender.com/) · [Round 3 source](https://github.com/sprakash2007/BriefReady/tree/round-3) · [Round 2 reference](https://briefready-webnex.streamlit.app/)

**WEBNEX · CodeUnited India 2026 · Round 3**  
Sai Prakash Behera · IIIT Bhubaneswar · Solo entrant

A message like “Maybe add a gallery” can become unpaid work if a draft treats it as agreed. BriefReady turns the message into an editable brief, keeps the source behind each decision and separates questions from work to quote. It opens directly with no account, installation, API key or paid service.

## Try the three Round 2 commitments

### 1. Check scope before quoting

> Build an online store. Include online payments. No online payments. No login. Maybe gallery.

Choose **Generate brief → Check scope**. One payment conflict, an optional gallery and a login exclusion appear together. Open the “No online payments” decision. Check the highlighted original clause and choose the exclusion if that reflects the client's intent. Otherwise leave the conflict open and ask the client. Undo restores the conflict. The check is advisory and export stays available.

### 2. Review mixed Hindi-English video requests

> 30 sec ki reel chahiye, footage main bhejunga, captions optional hain

Expect one reel, 30 seconds, footage from the client and a question about captions. Only the reel belongs on the checklist. In the separate built-in **Try a Hinglish reel** example the starting runtime is 45 seconds. Use **Add client reply → Try a sample reply** to check a proposed duration change before accepting it.

### 3. Keep approved versions and compare them

> Build a one-page bakery website. Add a cake enquiry form. No online payments. No login. Budget ₹15,000.

1. Generate the brief and save a version called Enquiry.
2. Add the reply “Reserve the slot immediately. Budget ₹25,000.” Review changes, accept the reservation and leave the new budget unchecked. Save a version called Booking.
3. Refresh and open **Versions**. Compare Enquiry to Booking. Download the Markdown change log. The enquiry is replaced by a reservation. The unchanged budget is ₹15,000 and the payment and login exclusions remain. The proposed ₹25,000 appears only in reply history.
4. Reopen Enquiry to check the original decision. Opening an old version creates an editable working copy and leaves the saved version intact.

## Run from a clean clone

Use Git, Python 3.12 and a modern browser. On Windows, use py -3.12 in place of python if necessary. These commands select the final branch. The default branch preserves Round 2.

```sh
git clone --branch round-3 --single-branch https://github.com/sprakash2007/BriefReady.git
cd BriefReady
python build_static.py
python -m http.server 8080 --bind 127.0.0.1 --directory public
```

Open [localhost](http://127.0.0.1:8080/). The static build uses only the Python standard library. Stop with Ctrl+C. If port 8080 is busy, choose another port in both the command and the address. For a single portable HTML file, run `python export_offline.py` and open BriefReady_Round_3.html. In Chromium, rapid reloads of HTML opened as a local file sometimes lost the tab draft. The file warns about this. Download the brief before refreshing. Use the same HTTP address for reliable access to saved versions.

### Optional Streamlit wrapper

```sh
python -m venv .venv
# macOS / Linux
source .venv/bin/activate
# Windows PowerShell users can activate with .\.venv\Scripts\Activate.ps1 instead
python -m pip install -r requirements.txt
python -m streamlit run streamlit_app.py
```

Open the local URL printed by Streamlit. The pinned wrapper serves the same interface in an iframe. Render publishes the static build from this branch with `python3 build_static.py` and output directory `public`. Deployment is manual. Published revision information is embedded in the accompanying study pages.

## What works

* Paste up to 5,000 characters or choose one of five examples. Inspect deliverables, details, exclusions, optional statements, contradictions and missing decisions.
* Trace a quote, turn highlighted words into a finding, edit descriptions, change labels, resolve alternatives or leave questions open. Check scope groups all conflicts, optional or unclear items and exclusions. Manual entries and recorded answers carry their own labels.
* Edit the ranked questions, answer them individually, and draft a friendly, concise or professional client message. The user controls what gets sent.
* Review the scope changes proposed by a reply. Conflicts start unchecked. Choose replacements, keep a message as reference, inspect changes and undo up to 20 recent actions. Consecutive identical replies are recognised.
* Track completed work, copy the checklist, questions or brief, and download plain text or Markdown. If clipboard access is denied, the app offers manual selection.
* Recover the draft, active tab, replies and checked tasks on refresh. Save named approvals, reopen, delete, compare any two and export the change log. Duplicate names are blocked even when case or outer spaces differ.

## How it works

1. **One interface.** The DOCUMENT string in streamlit_app.py contains the HTML, CSS, illustrations and JavaScript. export_offline.py reads this constant through Python's syntax tree without executing Streamlit. build_static.py writes the interface and the three research pages into public/.
2. **Evidence.** review() splits the original message at clause boundaries, preserving character offsets. Phrase rules recognise work, ownership, exclusions, negation, timing and uncertainty. Matching keys group contradictions. Questions are ranked by what could change the quote. Exact source slices are checked during extraction.
3. **Decisions.** The editor, scope check, checklist, questions and export use the same draft. Updates.propose matches a reply against the existing scope. Updates.merge applies selected changes and records the original reply separately. A reply may contain rejected proposals. Comparison records additions and removals, including repeated lines, and retains shared details and exclusions.
4. **Storage.** sessionStorage holds the working draft. localStorage holds named snapshots on that browser and website. Downloads are created locally. No application code sends brief text to a remote model, analytics service or database.

## Reproduce the tests

Run these commands in the project root after the static build. The browser tests use Python Playwright and Chromium. The parser suite uses Node.js 22 or newer, with no npm dependencies. The test data is fictional.

```sh
python -m pip install playwright==1.62.0
python -m playwright install chromium
python build_static.py
node tests/language.js
python tests/acceptance.py --out acceptance.json
python tests/decisions.py
python tests/refresh.py
python tests/trial.py
```

* **acceptance.py** runs 12 workflows at 10 widths from 320 to 1366 px, each in a fresh browser context. It checks real files byte for byte against previews, workflow-specific outcomes, refresh and overflow. A temporary loopback web server matches how the interface is hosted. The JSON includes the build digest, inputs, per-run duration, output digest and failures. Use `--workers 1` on a low-memory machine.
* **decisions.py** checks exact reply evidence, correction, keyboard focus, undo and invalid versions at four widths. **refresh.py** repeats the invalid-paste, correction and immediate reload sequence 100 times. **trial.py** uses synthetic entries on a temporary local server to verify all study pages and their downloads.
* **language.js** runs the 120 built-in checks, 30 request cases and a reply regression. **Run checks** in the app footer exposes the built-in set directly.
* For a longer tour, start Streamlit as above and run `python tests/journey.py` in a second activated shell. For static HTTP use BRIEFREADY_STATIC=1 and BRIEFREADY_URL=http://127.0.0.1:8080/ in that shell. Set CHROMIUM only if using a custom Chromium executable.

## Limits and outstanding validation

These rules support English and common Hindi-English phrases. Unfamiliar spellings, indirect instructions or long mixed clauses can be misread. Review the original quotes. An approval is a local label. It has no electronic signature. Shared browser profiles can read saved versions. Storage may be cleared, blocked or full. Download before leaving a shared device. There is no cloud sync. Unapplied dialog text and the undo stack do not survive refresh.

Five independent bakery attempts and bilingual review are still awaiting genuine participant records. Automated runs do not measure human performance. Use the [participant task](https://briefready-webnex.onrender.com/trial/) with a fresh profile for each volunteer. Keep the [observer log](https://briefready-webnex.onrender.com/observer/) separate. Measure elapsed time, missed exclusions and correct unaided exports. Ask bilingual readers to record independent interpretations in the [language review](https://briefready-webnex.onrender.com/review/) before checking the app. Download results locally, record the revision and keep participant data private.

## Roadmap and authorship

* First, run the two human checks above, group observed misses by cause, add regression cases and retest corrected flows.
* Next, expand the mixed-language examples from reviewed errors and add a recovery file that restores named snapshots on another device. Verify round-trip fidelity and safe handling of malformed files.
* Later, explore client approval links only with explicit sharing, expiry and revocation. Keep the browser-only workflow available.

Sai Prakash Behera is the sole WEBNEX entrant and supplied the project direction and Round 2 commitments. This branch continues the Round 2 implementation. ChatGPT and Codex substantially assisted with implementation, testing, debugging, deployment and documentation. The product itself uses local rules.
