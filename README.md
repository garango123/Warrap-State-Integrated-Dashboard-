# Warrap State Integrated Data Observatory

An interactive Streamlit dashboard for exploring county-level population, education and primary healthcare infrastructure indicators across the six counties of Warrap State, South Sudan.

## Features
- County filters applied across dashboard sections
- KPI summary cards and interactive Plotly charts
- Population, education, PHCC/PHCU and referral-hospital tables
- CSV downloads for every core dataset and data-quality checks
- Temporary population CSV upload with basic validation
- Data dictionary, provenance notes and explicit limitations
- Mobile-friendly layout and no account or password collection

## Run locally
```bash
pip install -r requirements.txt
streamlit run streamlit_app.py
```

## Important data integrity notes
The county population values currently sum to **1,696,671** (approximately 1.7 million). Education totals are computed from the county table: **1,286 primary schools, 86 secondary schools, 6 CEC centres and 3 TVET centres**. The healthcare inventory totals **23 PHCCs and 85 PHCUs (108 facilities)**.

The repository does not yet contain complete source documents or reporting dates for all indicators. Agriculture, livestock and climate numeric indices from the earlier prototype were removed because their source, units and calculation methods were not documented. Add validated datasets before restoring those analytical modules. A listed school or health facility should not be assumed operational.

## Deployment
Configure the Streamlit Community Cloud app to use `streamlit_app.py` as its main file. The dashboard is public-facing and does not require user accounts. Uploaded CSV data are session-only and are not persisted to GitHub or a database.
