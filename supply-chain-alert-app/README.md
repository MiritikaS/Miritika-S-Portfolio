# Supply Chain Disruption Alert Streamlit App

Public portfolio deployment for Miritika Sivasankaran's Supply Chain Disruption Alert System.

## What this app shows

- AI-powered supply chain risk monitoring concept
- n8n workflow steps
- Risk scoring framework
- Supplier alert simulator
- Workflow JSON preview

## Tools

- n8n
- Airtable
- NewsAPI
- Groq Llama 3
- Slack
- Streamlit

## Key metrics

- Monitoring cycle: 60 minutes
- Slack alert threshold: 7/10
- Early-warning window: 24-72 hours
- Analyst hours saved/year: 625+

## Deployment

Deploy on Streamlit Community Cloud:

1. Push this folder to a GitHub repository.
2. Go to https://share.streamlit.io/
3. Select the repo, branch `main`, and file `app.py`.
4. Click Deploy.

## Security note

This app does not include API keys. Add real NewsAPI, Groq, Airtable, or Slack credentials only through Streamlit secrets.
