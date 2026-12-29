# BriefReady

**WEBNEX · CodeUnited India 2026 · Round 3**  
Sai Prakash Behera · IIIT Bhubaneswar · Solo entrant

A vague request can turn an optional idea into hours of unpaid work. BriefReady turns a client message into an editable brief. Each finding links to the words behind it, and the checklist contains only confirmed work.

[Open BriefReady on Render](https://briefready-webnex.onrender.com/) · [Test report](TEST_REPORT.md) · [Browse the source](https://github.com/sprakash2007/BriefReady/tree/round-3)

The Round 3 release brings the scope check, Hindi-English review and version comparisons together with five interactive examples, draft and approval labels, optional version notes and timed usability trials.

## Run from a clean clone

Use Git and Python 3.12. The static build requires only the Python standard library. The default branch retains the Round 2 version. On Windows use `py -3.12` in place of `python` if needed.

```sh
git clone --branch round-3 --single-branch https://github.com/sprakash2007/BriefReady.git
cd BriefReady
python build_static.py
python -m http.server 8080 --bind 127.0.0.1 --directory public
```

Open [BriefReady locally](http://127.0.0.1:8080/). Stop the server with Ctrl+C. For a standalone copy, run `python export_offline.py` and open the resulting BriefReady_Round_3.html. Use the same origin and browser profile to see previously saved versions. Local files, the public site and localhost have separate storage. Render runs `python3 build_static.py` on this branch and serves `public/`.

## Try the three commitments

### 1. Check what is safe to quote

> Build an online store. Include online payments. No online payments. No login. Maybe gallery.

Choose **Generate brief → Check scope**. One payment conflict, an optional gallery and a login exclusion appear together. Open the decision for “No online payments”. Check the highlighted clause, then choose the exclusion if that reflects the client's intent. Otherwise leave the conflict open and ask the client. Undo restores the conflict. Use the Review findings shortcut on narrow screens.

### 2. Review a Hindi-English video request

> Mujhe 45 sec ki reel chahiye, footage aap provide karna, captions nahi chahiye, music optional hai.

Expect one 45-second reel with footage sourced by the editor. Captions are excluded and music is an open question. Try changing “aap provide karna” to “main bhejunga” and regenerate. The client now supplies the footage. The built-in Hinglish reel example also includes a sample reply with a new runtime.

### 3. Compare the original quote with a revised booking flow

> Build a one-page bakery website. Add a cake enquiry form. No online payments. No login. Budget ₹15,000.

1. Generate the brief. Choose **Save version**, name it Enquiry, choose Approved and add a note.
2. Use **Add client reply** with “Reserve the slot immediately. Budget ₹25,000.” Accept the reservation change and leave the new budget unchecked. Save Booking as a Draft.
3. Refresh. Open **Versions**, compare Enquiry to Booking and download the Markdown change log. The reservation replaces the enquiry. The retained budget is ₹15,000. Payments and login remain excluded. The proposed ₹25,000 appears in the reply history only.
4. Version notes are omitted from both client exports and the default change log. Tick **Include version notes in the change log** to export the notes. The log includes raw client replies, so review it before sharing.
5. Reopen Enquiry to work on a copy. Mark a saved version Approved or Draft at any time. Its contents and saved date stay unchanged. Approval is a local label you set, with no signature or message to a client.

## Features and implementation

- Five examples and free text input up to 5,000 characters. English and common Hindi-English phrasing are supported. The rules distinguish deliverables, facts, exclusions, optional requests, contradictions and missing decisions.
- Evidence highlighting, manual additions from selected text, editable descriptions and labels, resolution controls, original messages and an undo history of up to 20 edits.
- Ranked questions, individual answers and editable client messages in three tones. New replies propose changes. Conflicts start unchecked. Repeated replies are recognised.
- A checklist, local copy controls, manual copy fallback and plain text or Markdown downloads. Changes to the checklist appear in the preview.
- Named snapshots, case-insensitive duplicate prevention, note controls, comparison in either direction and status labels. Older Round 3 snapshots created without a status appear as Approved. A change in another tab is checked before a status change or deletion.
- Separate timed trials with anonymous device-local results. A download request and observer-confirmed correctness are distinct fields. The regular draft returns after the trial.
- Keyboard input, labelled controls, visible focus, a compact layout and mobile shortcuts to findings and replies.

### Code layout

- `streamlit_app.py` contains the canonical HTML, CSS, JavaScript and illustrations in the DOCUMENT string. The optional Streamlit wrapper embeds it in an iframe.
- `export_offline.py` reads DOCUMENT through Python’s syntax tree. `build_static.py` writes the same page to `public/index.html` and builds the research pages under `public/`. The static build uses only Python’s standard library.
- `review()` matches clauses and retains original character offsets. `Updates.propose()` derives changes. `Updates.merge()` applies the selected decisions and keeps the raw reply separately. The scope check, editor and export share one draft.
- Tab recovery uses sessionStorage. Saved versions and anonymous trial summaries use localStorage. No backend or model receives client messages. Other people using this browser profile can see saved work. Delete saved versions and trial logs on shared devices.

### Optional Streamlit wrapper

```sh
python -m venv .venv
# macOS or Linux
source .venv/bin/activate
# Windows PowerShell users can run .\.venv\Scripts\Activate.ps1 instead
python -m pip install -r requirements.txt
python -m streamlit run streamlit_app.py
```

The tested release target is the static HTML. For the optional wrapper, start Streamlit first and run `python tests/journey.py` in a second activated shell with Playwright installed.

## Completed human trials

On 29 December 2026, all five participants exported a correct bakery brief without help on build `8126fa5`. Median time was **76.5 seconds**. All five files kept the ₹15,000 budget and excluded login and online payments. Two Hindi–English readers also reviewed five messages each. They rated the quotes accurate and agreed with the classifications in all **10 comparisons**.

See the [human trial results](TEST_REPORT.md#completed-human-trials) for the scoring criteria, times and limits of this small study.

## Run a new timed usability trial

Open **Usability trials** in the footer. Choose Bakery website or Hinglish reel. With the participant’s permission, start the trial and ask them to produce a brief independently. The app protects the current draft while the sample is open.

After they download their brief or decide to stop, choose **Finish trial**. Inspect the actual file. A recorded click alone cannot establish that the exported brief is correct. Select the appropriate outcome and save the attempt, or discard a practice run. The estimate of missed exclusions uses the last requested download. The timer measures wall time until the finish dialog opens. The timer continues if the task is resumed. Median time refers to attempts marked correct without help. An attempt count cannot establish how many different people took part.

The dashboard stores the task, elapsed seconds, last requested file type, possible missed exclusions and observer outcome. It excludes names and message text. Use **Download log** to retain a Markdown copy. **Clear log** requires confirmation.

To repeat the five-person bakery check, follow [the observer guide](trial/observer.md) with separate fresh browser profiles. Local pages include [the participant task](http://127.0.0.1:8080/trial/), [the observer log](http://127.0.0.1:8080/observer/) and [the bilingual review](http://127.0.0.1:8080/review/). Their records are separate from the in-app practice dashboard. Automated test data is confined to disposable test profiles.

## Reproduce the tests

Use Python 3.12, Node.js 22 or newer and Playwright with Chromium. The browser tests serve the build on a temporary loopback port, with a separate offline check. Set CHROMIUM to an existing Chromium executable if required.

```sh
python -m pip install playwright==1.62.0
python -m playwright install chromium
python build_static.py
node tests/language.js
python tests/acceptance.py --out acceptance.json
python tests/refresh.py
python tests/decisions.py
python tests/review.py
python tests/portable.py
python tests/trial.py
```

For the longer static browser tour, use `BRIEFREADY_STATIC=1 python tests/journey.py` on macOS or Linux. In PowerShell set `$env:BRIEFREADY_STATIC="1"` and run `python tests/journey.py`. See [the test report](TEST_REPORT.md) and [the complete result matrix](evidence/acceptance.json). Use `--workers 1` with the acceptance script on a low-memory machine.

## Limitations and next steps

Unfamiliar wording, complex negations and long mixed clauses can still be misread. Verify the highlighted quote before sending a price. The undo stack and unapplied dialog edits are temporary. Local file recovery depends on browser settings. Download a copy before closing or refreshing, particularly when storage is blocked, full or temporary. There is no cross-device sync.

1. Repeat the trial with a booking request and a proposed price change. Compare unaided exports, missed exclusions and completion times with the bakery results.
2. Test new Hindi–English replies about footage ownership and optional work. Turn disputed phrases into regression cases and preserve the original quotes.
3. Add an opt-in portable backup for saved versions. Verify round-trip fidelity and malformed data handling before considering any shared approval links.

Sai Prakash Behera is the sole WEBNEX entrant and supplied the project direction and Round 2 commitments. ChatGPT and Codex assisted with implementation, testing, debugging and documentation. The product uses deterministic local rules.
