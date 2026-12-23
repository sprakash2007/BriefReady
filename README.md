# BriefReady 3.0 for Streamlit

WEBNEX · Sai Prakash Behera

The complete BriefReady interface, artwork and rules are embedded in streamlit_app.py. No API key or database is required. The client request stays in the browser. Save a copy before refreshing or closing the page.

## Streamlit Community Cloud

Put streamlit_app.py and requirements.txt together in the root of the BriefReady GitHub repository. At https://share.streamlit.io/ choose Create app and use the existing GitHub app option. Select the BriefReady repository, its main branch and streamlit_app.py. Choose Python 3.12 in Advanced settings, then deploy.

## Run locally

From the project folder with Python 3.12 installed, run the following.

    python -m pip install -r requirements.txt
    python -m streamlit run streamlit_app.py

## Quick check

Select Run checks at the bottom of the page. All 120 built-in checks should pass. Select College fest, Generate brief, Add client reply, Try a sample reply, Review changes and Apply changes. The checklist should show three deliverables. The budget remains at ₹15,000 until you accept the change. Four questions should still be open.

## Links

- Original live version https://briefready-webnex.spbehera2007.chatgpt.site/
- Browser application source and tests https://briefready-webnex.spbehera2007.chatgpt.site/source/
