# BriefReady

**WEBNEX · CodeUnited India 2026 · Round 3 review branch**  
Sai Prakash Behera · IIIT Bhubaneswar · Solo participant

A freelancer can turn a client's message into a scope, check the source of each finding, ask questions and decide which changes to quote. [Open the public Round 3 app](https://briefready-webnex.onrender.com/). The [original Streamlit site](https://briefready-webnex.streamlit.app/) remains the Round 2 reference. There is no account, API key, model download or database.

## Published version

Give two bilingual readers the [independent language review](https://briefready-webnex.onrender.com/review/) after the bakery trial. They enter their own interpretations first, compare them to the app and download their anonymous review. Keep both returned files private. No review is uploaded automatically.

The [participant task](https://briefready-webnex.onrender.com/trial/) is the only trial link participants need. The [observer log](https://briefready-webnex.onrender.com/observer/) contains the scoring key. Anyone with the observer URL can open a blank form. Records stay in that browser profile. Download results after each session, especially before closing a private window. A change of website address does not migrate saved data.

On 27 December 2026, the Render app at revision a8f7b1c passed 120/120 built-in checks. The observer form and participant task opened without sign-in, and Open BriefReady led to the app. The app HTML matched the previously tested export byte for byte.

For the static build, use a clean clone and run `python build_static.py` from the repository root, then `python -m http.server 8080 --bind 127.0.0.1 --directory public`. Visit [the static app](http://127.0.0.1:8080/), [participant task](http://127.0.0.1:8080/trial/) [observer log](http://127.0.0.1:8080/observer/) and [language review](http://127.0.0.1:8080/review/). The build regenerates the four HTML files in public/ and consumes the generated offline file. The hosted site uses the same build command and publish directory with automatic deployment off.


The separate Round 3 site serves the HTML extracted from the same streamlit_app.py used in this branch. It runs entirely in the browser. The Python wrapper is available for local verification. The two websites use separate browser storage. Saved versions stay on the origin where you created them. The public build is deployed separately from GitHub, so a branch edit does not update it automatically.

## Run from a clean clone

Install Git and Python 3.12. In a terminal run

```sh
git clone --branch round-3 --single-branch https://github.com/sprakash2007/BriefReady.git
cd BriefReady
python -m venv .venv
```

Activate with `.venv\Scripts\Activate.ps1` in Windows PowerShell or `source .venv/bin/activate` on macOS or Linux. If your machine names Python 3.12 differently, use `py -3.12` or `python3.12` for the venv command. Then run

```sh
python -m pip install -r requirements.txt
python -m streamlit run streamlit_app.py --server.address=127.0.0.1 --server.port=8501
```

Open [the local app](http://127.0.0.1:8501) in a modern browser with JavaScript enabled. Leave the terminal open. Stop with Ctrl+C. If port 8501 is busy, choose a different port and set BRIEFREADY_URL for the test below.

### Offline trial copy

With just Python 3.12, run `python export_offline.py` from the repository folder. Open the generated `BriefReady_Round_3.html` in a desktop browser. This is the same HTML as the embedded app. The script replaces any previous export of that name. File-based storage behaviour varies by browser and path. Keep a downloaded copy of the brief. The app sends no client data to a server. The optional source link opens GitHub.

For an uncoached trial, use the same revision and delivery method for everyone. Do not send participants the scoring key or instructions in this README. Record the tested revision with `git rev-parse --short HEAD`.

## Three commitments and how to check them

1. **Uncoached usability trial.** Materials are ready. No participant outcomes have been recorded. Arrange five independent students or freelancers. Give each only the [participant task](trial/participant.md) with a fresh browser profile. Keep the [observer key](trial/observer.md) separate. Record time, each missed exclusion and unaided correct export in a private copy of [results.csv](trial/results.csv). Keep personal information out of this public repository.
2. **Hindi-English and video work.** Select Try a Hinglish reel and Generate brief. Only the reel should be a deliverable. The client provides footage, the cut is 45 seconds, music is excluded and captions are open. Inspect quotes. Add client reply → Try a sample reply → Review changes. Captions start selected and the new duration requires a decision. [Independent bilingual cases](trial/bilingual.md) and [review records](trial/language-results.csv) still need human review.
3. **Approved versions.** Generate the bakery task below. Save version as Enquiry. Add the reply below, accept the reservation and leave the changed budget unchecked. Save as Reservation. Refresh. Under Versions compare Enquiry to Reservation and download the Markdown change log. The enquiry becomes a reservation, capacity needs clarification and ₹15,000 stays agreed. Reply history includes the rejected proposal for reference. Reopen Enquiry to verify the original form, budget and exclusions are intact.

> Build a one-page bakery website. Add a cake enquiry form. No online payments. No login. Budget ₹15,000.

> Reserve the slot immediately. Budget ₹25,000.

## Feature inventory

- Start with pasted text up to 5,000 characters or five examples. Check confirmed tasks, factual details, exclusions, unclear wording, contradictions and missing decisions against source quotes.
- Add a highlighted phrase, correct text, reclassify items, resolve conflicts, add or remove questions and record individual answers. Edit a friendly, concise or professional client message before copying it. Nothing is sent automatically.
- Review a whole reply, inspect replacements and apply selected proposals. See previous messages, last changes and up to 20 undo checkpoints per open editing session.
- Track deliverables and completion. Copy a brief, questions or checklist. Preview plain text and Markdown, then copy or download the brief. Clipboard denial offers manual selection.
- Recover the request, draft, accepted replies, edits, active section and checklist on refresh. Explicitly save named copies, reopen, delete, compare any pair and download changes. Reopening replaces the draft after confirmation. Duplicate names are blocked regardless of case.

## How it works

Python serves the self-contained HTML, CSS, SVG and JavaScript in streamlit_app.py through Streamlit 1.69.0's iframe. Input is handled inside the browser. No app code sends the client text to Python or a third party.

1. review splits clauses and records their original character offsets. Rules assign categories, detect conflicts and rank missing decisions. The editor shares the same items and gaps with the checklist and question list.
2. Updates.propose matches incoming decisions to existing keys. Conflicts start unchecked. Updates.merge applies the selected changes and keeps the original message. A consecutive identical message is ignored. Undo uses in-memory snapshots.
3. Session storage holds the working draft. Separate browser local storage entries hold explicit approvals. Version comparison uses changes in displayed scope, questions and checklist status. Raw reply history is separated from approved decisions. Export uses browser-generated files.

**Limits.** This is phrase matching. Regional spellings, long clauses with multiple owners, indirect requests and mixed scripts can be misclassified. Check the quoted evidence and correct the scope before pricing. A saved approval is a user-labelled snapshot, not a signature. Copies are readable by anyone sharing the same browser profile and origin. Storage can be blocked, cleared or full. Use Preview & export to download before leaving. There is no cross-device sync. Unapplied dialog input and undo history do not survive refresh. A repeated reply with different whitespace may be treated as new.

## Reproduce verification

Use Run checks in the footer for the 120 built-in cases. For regression tests install Node.js 22 or newer and use a second terminal in the same directory and activated virtual environment. Leave Streamlit running.

```sh
node tests/language.js
python -m pip install playwright==1.62.0
python -m playwright install chromium
python tests/journey.py
python build_static.py
python tests/trial.py
```

The trial test starts a temporary local server and uses synthetic entries in isolated profiles. Run `python export_offline.py` again before the offline test because the build moves the standalone HTML into public/.

The browser test defaults to the local URL above. CHROMIUM may point to an installed Chromium executable. Set BRIEFREADY_SHOTS to an existing directory to capture desktop screenshots. Use a local test instance. Each width gets a clean profile. For the offline run, set BRIEFREADY_STATIC to 1, BRIEFREADY_URL to the file URI printed by the command below and WIDTHS to 1280,390,320 before running the same Python test. Remove BRIEFREADY_STATIC when returning to Streamlit.

```sh
python -c "from pathlib import Path; print(Path('BriefReady_Round_3.html').resolve().as_uri())"
```

**Observed on 27 December 2026 IST.** Node 24 ran all 120 checks and 30 additional request cases plus a reply regression. Playwright ran the Streamlit iframe in Chromium 158 at 1280, 1024, 768, 430, 390 and 320 CSS pixels. All six journeys passed. The offline HTML passed the same journey at 1280, 390 and 320 pixels. The browser repeats the 120 checks. Do not count these as unique new cases. Coverage includes validation, a duplicate name and repeated reply, storage errors, original approval recovery, comparison of nonadjacent versions, two export formats matching preview, and the college fest regression. The fest moves from two tasks and six questions to three tasks and four questions, retaining ₹15,000. Tests caught a negated footage offer and review identified confusing presentation of rejected proposals. Both were corrected. A second review found “bina login” incorrectly excluding a site, input footage length being used as output duration and a shared exclusion dropping one audio element. These cases are covered by the expanded tests. Repeated replies show a clear notice, oversize drafts prompt the user to shorten them and the download action is labelled Preview & export. The public Round 3 link opened without a sign-in prompt. Its 120 built-in checks passed. The Hinglish example retained the 45-second cut and optional captions on refresh. Both export options appeared. The additional tests cover shared optional music and captions, footage supplied by the client or editor, and duration bounds such as “under 30 seconds”. The three trial pages passed separate browser checks at 1280, 390 and 320 pixels. Trial downloads identify the build from RENDER_GIT_COMMIT, the Git checkout or a local marker. Earlier unverified rows keep a separate label. Physical phones, other browser engines and real participants remain unverified.

## Ownership and next steps

Sai Prakash Behera is the sole WEBNEX entrant and supplied the project direction, scope and Round 2 commitments. This branch continues the Round 2 Streamlit implementation at d0815a1. AI tools provided substantial assistance with code, tests, debugging, documentation, trial materials and the draft report. Automated checks are separate from human evaluation.

Before submission, complete both human reviews, fix observed errors and repeat these checks on the selected release. After the event, prioritise the most frequent missed exclusion from the trial, expand language cases using consented anonymised examples, then test storage and downloads on physical phones and additional browsers. Measure progress with the same uncoached task and repeatable regression cases.
