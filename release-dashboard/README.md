# Release readiness dashboard

Go/no-go rules live in `src/decision.py`. AI only writes the summary. All data is dummy data.

    pip install -r requirements.txt
    python -m pytest
    streamlit run app.py
