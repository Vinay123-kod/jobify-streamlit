# Jobify — Professional Streamlit UI

## Run on macOS
```bash
cd jobify_streamlit_professional
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```
Open http://localhost:8501.

Includes a professional dashboard, job search and filters, application pipeline, saved jobs, and add-opportunity form.

Note: this is a standalone UI starter with session-only demo data. It is not yet connected to the original Django database, authentication, or backend. Integrate persistent storage and secure authentication before production use.
