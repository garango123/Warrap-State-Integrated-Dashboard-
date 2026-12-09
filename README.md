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


## Phase 2: verified indicator ingestion and reporting

The **Data manager** tab accepts a county-level CSV with these columns:

`County, Indicator, Value, Unit, Reporting Period, Source, Source URL`

A blank template is available at `data/templates/warrap_indicator_template.csv` and from inside the dashboard. Rows are checked for recognised county names, numeric values and required source metadata. Valid rows can be charted, inspected and downloaded. The upload remains in the active Streamlit session; it is not written to GitHub or shared with other users.

The dashboard also generates a downloadable PDF snapshot using the active county filters. It includes population, education and healthcare summary tables and, when uploaded, a limited table of verified indicators.

### Recommended data governance before public release
1. Record the responsible institution and a named data steward for each dataset.
2. Keep the original source file and source URL, collection date, reporting period, unit and definition.
3. Review county spellings, duplicates, missing values and outliers before publishing.
4. Add a version number and approval date when a dataset is accepted.
5. Do not upload personal, patient-identifiable or otherwise confidential records.

### Mapping and additional sector modules
A county map and agriculture, livestock, nutrition, food-security and climate dashboards should only be populated after reliable boundary files and documented datasets are obtained. The current app intentionally avoids fabricating coordinates or indicator values.
