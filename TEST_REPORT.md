# BriefReady · Round 3 release checks

**Final verification · 29 December 2026, India**  
**160 of 160 end-to-end workflows passed** on a local HTTP server. Every run used an isolated Chromium context and a real file download. Each of 16 scenarios was tested at 10 viewport widths. Half of the exports were plain text and half were Markdown. All 160 downloads matched their previews byte for byte.

The standalone HTML and the app rebuilt from source have this SHA-256 digest.

```
408bfbc1810f2a42b83af03258c8164774e0d7fcf992af47f9377ca80a0ef64e
```

## Main scenarios

| Area | Cases | Runs passed |
| --- | --- | --- |
| Quoting decisions | Payment conflict, optional gallery, edited exclusion | 30/30 |
| Video briefs | Hinglish reel, follow-up wording, mixed-language runtime, Devanagari, conversion, English, editor ownership, target before source | 80/80 |
| Client conversation | Record a direct answer and check the exported brief | 10/10 |
| Saved scope | Bakery change of scope, version status and private notes | 20/20 |
| Creative work | Product photography with a specific quantity and a video exclusion | 10/10 |
| Recovery and bad input | Empty, numeric, punctuation, over-length, malformed local records and markup as plain text | 10/10 |

Widths were 320, 360, 375, 390, 430, 600, 768, 900, 1024 and 1366 CSS pixels. The [raw matrix](evidence/acceptance.json) contains all input strings, browser versions, results, durations and export digests. Timestamps are in UTC. Automation times do not measure human speed.

## Additional checks

| Suite | Result | Evidence |
| --- | --- | --- |
| Invalid paste, correction and immediate reload | 100/100 across five widths | [Refresh log](evidence/refresh.txt) |
| Offline app opened directly | 10/10 across five examples and two widths, including refresh and download | [Portable log](evidence/portable.txt) |
| Parser and updates | 140 built-in checks, 30 additional language cases and a follow-up regression passed | [Language log](evidence/language.txt) |
| Longer start-to-finish tour | Passed at six widths | [Journey log](evidence/journey.txt) |
| Linked evidence, corrections, focus and undo | Passed at four widths | [Decision log](evidence/decisions.txt) |
| Timed tasks, return to draft, storage failures and earlier versions | Passed at four HTTP widths and one direct file width | [Review log](evidence/review.txt) |
| Standalone trial and observation forms | Passed at three widths using fictional records | [Forms log](evidence/trial.txt) |

## What changed after testing

- Preserved the Round 3 interpretation of who provides footage when a request excludes captions. Added support for a duration written before the source length and for common missing commas in Hinglish.
- Kept photo counts and social post counts in the deliverables. Separated login exclusions from requested forms. A shared exclusion can cover a list ending in “or”.
- Left the bakery budget unchanged when replacing an enquiry with an immediate reservation. The rejected budget remains identifiable in the reply history. Version notes require an explicit opt-in for the change log.
- Verified a full or blocked storage area produces a warning. A stale tab cannot remove a newer version with the same name in the tested sequence.
- Timed tests keep the working draft separate. A download request alone never counts as a correct unaided export. All automated trial records were isolated from the delivered app.

## Boundaries

These are local tests of the exact static release build, using Chromium 158.0.8127.0, Playwright 1.62.0, Python 3.12.16 and Node.js 24.24.0. The local suite covers the static build in Chromium. The optional Streamlit wrapper, other browser engines, physical phones and independent human trials require separate testing. Unknown wording can still be misclassified. Local file storage varies across browsers. Check the original wording and download important briefs before leaving the page.
