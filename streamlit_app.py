import streamlit as st
import pandas as pd
import plotly.express as px
from io import BytesIO
from datetime import datetime
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle

st.set_page_config(
    page_title="Warrap State | Integrated Data Observatory",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

COUNTIES = ["Gogrial East", "Gogrial West", "Tonj East", "Tonj North", "Tonj South", "Twic"]

POPULATION = pd.DataFrame({
    "County": ["Tonj North", "Tonj East", "Tonj South", "Gogrial West", "Gogrial East", "Twic"],
    "Population": [304899, 213429, 159623, 450174, 190113, 378433],
})
EDUCATION = pd.DataFrame({
    "County": ["Gogrial West", "Twic", "Gogrial East", "Tonj North", "Tonj South", "Tonj East"],
    "Primary Schools": [315, 288, 234, 209, 109, 131],
    "Secondary Schools": [26, 15, 11, 9, 22, 3],
    "CEC Centers": [1, 1, 1, 1, 1, 1],
    "TVET Centers": [1, 1, 0, 0, 1, 0],
})
HEALTH = pd.DataFrame({
    "County": ["Twic", "Tonj South", "Tonj North", "Tonj East", "Gogrial West", "Gogrial East"],
    "PHCCs": [8, 2, 4, 2, 5, 2],
    "PHCUs": [15, 10, 17, 11, 19, 13],
})
REFERRALS = pd.DataFrame({
    "Hospital": ["Kuajok State Hospital", "Tonj Civil Hospital", "Turalei Hospital", "Marial Lou Hospital"],
    "Town / locality": ["Kuajok Town", "Tonj Town", "Turalei Town", "Marial Lou Payam"],
    "County": ["Gogrial West", "Tonj South", "Twic", "Tonj North"],
    "Role described in source dataset": [
        "Main state capital hub", "Southern zone hub",
        "Northern border areas", "Northwestern interior",
    ],
})

st.markdown("""
<style>
:root { color-scheme: light; }
.block-container {padding-top: 1.4rem; padding-bottom: 2.5rem; max-width: 1500px;}
.hero {padding: 1.5rem 1.8rem; border-radius: 18px; color: white;
background: linear-gradient(115deg,#102a43 0%,#176b87 58%,#2a9d8f 100%); margin-bottom:1.2rem;}
.hero h1 {color:white!important; margin:0; font-size:2.05rem;}
.hero p {color:#e5f4f5!important; margin:.45rem 0 0 0;}
.metric-note {font-size:.78rem;color:#64748b;}
[data-testid="stMetric"] {background:#fff;border:1px solid #e2e8f0;padding:15px 17px;border-radius:14px;box-shadow:0 2px 8px #0f172a0a;}
[data-testid="stTabs"] button {font-weight:600;}
</style>
""", unsafe_allow_html=True)

def fmt(n):
    return f"{int(n):,}"

def csv_download(df, label, filename):
    st.download_button(label, df.to_csv(index=False).encode("utf-8"),
                       file_name=filename, mime="text/csv", use_container_width=True)

def make_pdf_report(population, education, health, indicators=None):
    """Create a concise PDF snapshot of the currently filtered dashboard data."""
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4, rightMargin=38, leftMargin=38, topMargin=38, bottomMargin=38)
    styles = getSampleStyleSheet()
    story = [
        Paragraph("Warrap State Integrated Data Observatory", styles["Title"]),
        Paragraph(f"Dashboard snapshot generated {datetime.now().strftime('%d %B %Y, %H:%M')}", styles["Normal"]),
        Spacer(1, 12),
        Paragraph("Population", styles["Heading2"]),
    ]
    rows = [["County", "Population"]] + [[str(x.County), f"{int(x.Population):,}"] for x in population.itertuples()]
    rows.append(["TOTAL", f"{int(population['Population'].sum()):,}"])
    table = Table(rows, repeatRows=1, colWidths=[250, 180])
    table.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,0), colors.HexColor("#176b87")),
        ("TEXTCOLOR", (0,0), (-1,0), colors.white),
        ("GRID", (0,0), (-1,-1), .4, colors.HexColor("#cbd5e1")),
        ("BACKGROUND", (0,-1), (-1,-1), colors.HexColor("#e2e8f0")),
        ("FONTNAME", (0,0), (-1,0), "Helvetica-Bold"),
    ]))
    story.extend([table, Spacer(1, 14), Paragraph("Education infrastructure", styles["Heading2"])])
    erows = [["County", "Primary", "Secondary", "CEC", "TVET"]]
    for x in education.itertuples():
        erows.append([x.County, str(x[2]), str(x[3]), str(x[4]), str(x[5])])
    et = Table(erows, repeatRows=1)
    et.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,0), colors.HexColor("#176b87")),
        ("TEXTCOLOR", (0,0), (-1,0), colors.white),
        ("GRID", (0,0), (-1,-1), .4, colors.HexColor("#cbd5e1")),
    ]))
    story.extend([et, Spacer(1, 14), Paragraph("Primary healthcare infrastructure", styles["Heading2"])])
    hrows = [["County", "PHCCs", "PHCUs"]] + [[x.County, str(x.PHCCs), str(x.PHCUs)] for x in health.itertuples()]
    ht = Table(hrows, repeatRows=1)
    ht.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,0), colors.HexColor("#176b87")),
        ("TEXTCOLOR", (0,0), (-1,0), colors.white),
        ("GRID", (0,0), (-1,-1), .4, colors.HexColor("#cbd5e1")),
    ]))
    story.extend([ht, Spacer(1, 14)])
    if indicators is not None and not indicators.empty:
        story.append(Paragraph("Uploaded indicators (session only)", styles["Heading2"]))
        irows = [["County", "Indicator", "Value", "Unit", "Period"]]
        for _, x in indicators.head(25).iterrows():
            irows.append([str(x["County"]), str(x["Indicator"]), str(x["Value"]), str(x["Unit"]), str(x["Reporting Period"])])
        it = Table(irows, repeatRows=1)
        it.setStyle(TableStyle([
            ("BACKGROUND", (0,0), (-1,0), colors.HexColor("#176b87")),
            ("TEXTCOLOR", (0,0), (-1,0), colors.white),
            ("GRID", (0,0), (-1,-1), .35, colors.HexColor("#cbd5e1")),
            ("FONTSIZE", (0,0), (-1,-1), 7),
        ]))
        story.append(it)
    story.extend([
        Spacer(1, 16),
        Paragraph("Data caution: These are descriptive working-dataset values. Confirm source documents, reporting periods, units and operational status before using them for official decisions.", styles["Italic"]),
    ])
    doc.build(story)
    return buffer.getvalue()

def validate_population(df):
    required = {"County", "Population"}
    if not required.issubset(df.columns):
        return False, "CSV must contain County and Population columns."
    try:
        df["Population"] = pd.to_numeric(df["Population"], errors="raise")
    except Exception:
        return False, "Population values must be numeric."
    if df["Population"].isna().any() or (df["Population"] < 0).any():
        return False, "Population values must be non-negative and not empty."
    return True, ""

st.markdown("""
<div class="hero">
  <h1>Warrap State Integrated Data Observatory</h1>
  <p>County-level indicators for population, education and primary healthcare infrastructure.</p>
</div>
""", unsafe_allow_html=True)

with st.sidebar:
    st.image("https://upload.wikimedia.org/wikipedia/commons/thumb/7/7a/Flag_of_South_Sudan.svg/320px-Flag_of_South_Sudan.svg.png", width=115)
    st.title("Explore the data")
    selected_counties = st.multiselect("Counties", COUNTIES, default=COUNTIES)
    st.caption("Filters apply to the charts and tables across the dashboard.")
    st.divider()
    st.markdown("**Data status**")
    st.info("The repository does not provide reporting years or source documents for every indicator. Treat figures as working dataset values pending official verification.")
    st.caption(f"Dashboard refreshed: {datetime.now().strftime('%d %b %Y, %H:%M')}")

pop = POPULATION[POPULATION["County"].isin(selected_counties)].copy()
edu = EDUCATION[EDUCATION["County"].isin(selected_counties)].copy()
health = HEALTH[HEALTH["County"].isin(selected_counties)].copy()
school_total = int(edu["Primary Schools"].sum() + edu["Secondary Schools"].sum())
facility_total = int(health["PHCCs"].sum() + health["PHCUs"].sum())
population_total = int(pop["Population"].sum())

tab_overview, tab_population, tab_education, tab_health, tab_explorer, tab_manager, tab_method = st.tabs([
    "🏠 Overview", "👥 Population", "🎓 Education", "🏥 Healthcare", "🧭 Data explorer", "📥 Data manager", "ℹ️ Methodology"
])

with tab_overview:
    st.subheader("Warrap at a glance")
    a,b,c,d = st.columns(4)
    a.metric("Population (listed county values)", fmt(population_total), help="Sum of the six county values in the repository dataset; not a live population estimate.")
    b.metric("Primary schools", fmt(edu["Primary Schools"].sum()))
    c.metric("Secondary schools", fmt(edu["Secondary Schools"].sum()))
    d.metric("PHCCs + PHCUs", fmt(facility_total))
    st.caption("Totals change when you filter counties in the sidebar.")
    left,right = st.columns([1.35,1])
    with left:
        st.markdown("#### Population distribution")
        fig = px.bar(pop.sort_values("Population", ascending=True), x="Population", y="County",
                     orientation="h", text="Population", color="Population",
                     color_continuous_scale="Tealgrn", template="plotly_white")
        fig.update_traces(texttemplate="%{text:,.0f}", textposition="outside")
        fig.update_layout(height=390, coloraxis_showscale=False, margin=dict(l=5,r=25,t=20,b=10))
        st.plotly_chart(fig, use_container_width=True)
    with right:
        st.markdown("#### Education infrastructure")
        ed_long = edu.melt(id_vars="County", value_vars=["Primary Schools","Secondary Schools"],
                           var_name="School level", value_name="Count")
        fig2 = px.bar(ed_long, x="School level", y="Count", color="School level",
                      barmode="group", text="Count", template="plotly_white")
        fig2.update_layout(height=390, showlegend=False, margin=dict(l=5,r=5,t=20,b=10))
        st.plotly_chart(fig2, use_container_width=True)
    st.markdown("#### Key observations")
    if not pop.empty:
        largest = pop.loc[pop["Population"].idxmax()]
        smallest = pop.loc[pop["Population"].idxmin()]
        st.write(f"- **{largest['County']}** has the largest listed population ({fmt(largest['Population'])}); **{smallest['County']}** has the smallest ({fmt(smallest['Population'])}).")
    if not edu.empty:
        primary_lead = edu.loc[edu["Primary Schools"].idxmax()]
        st.write(f"- **{primary_lead['County']}** has the highest listed number of primary schools ({fmt(primary_lead['Primary Schools'])}).")
    st.warning("These are descriptive comparisons of the values currently stored in this project, not evidence of service quality, coverage, access or current operating status.")

with tab_population:
    st.subheader("Population by county")
    st.write("The six county values sum to **1,696,671** in the source table. This is consistent with the rounded headline of about 1.7 million, but the source year and projection method still need documentation.")
    if not pop.empty:
        col1,col2 = st.columns(2)
        with col1:
            fig = px.bar(pop, x="County", y="Population", color="County", text="Population", template="plotly_white")
            fig.update_traces(texttemplate="%{text:,.0f}", textposition="outside")
            fig.update_layout(showlegend=False, height=420)
            st.plotly_chart(fig, use_container_width=True)
        with col2:
            fig = px.pie(pop, names="County", values="Population", hole=.48, template="plotly_white")
            fig.update_layout(height=420, legend_title="County")
            st.plotly_chart(fig, use_container_width=True)
        st.dataframe(pop.sort_values("Population", ascending=False), use_container_width=True, hide_index=True)
        csv_download(pop, "⬇️ Download population data", "warrap_population.csv")
    else:
        st.info("Select at least one county in the sidebar.")

with tab_education:
    st.subheader("Education infrastructure")
    if not edu.empty:
        x1,x2,x3,x4 = st.columns(4)
        x1.metric("Primary schools", fmt(edu["Primary Schools"].sum()))
        x2.metric("Secondary schools", fmt(edu["Secondary Schools"].sum()))
        x3.metric("CEC centres", fmt(edu["CEC Centers"].sum()))
        x4.metric("TVET centres", fmt(edu["TVET Centers"].sum()))
        long = edu.melt(id_vars="County", var_name="Institution type", value_name="Count")
        fig = px.bar(long, x="County", y="Count", color="Institution type", barmode="group",
                     template="plotly_white", text_auto=True)
        fig.update_layout(height=480, xaxis_title="", yaxis_title="Number listed")
        st.plotly_chart(fig, use_container_width=True)
        st.dataframe(edu, use_container_width=True, hide_index=True)
        csv_download(edu, "⬇️ Download education data", "warrap_education.csv")
    else:
        st.info("Select at least one county in the sidebar.")
    st.caption("CEC and TVET totals reflect the current six-row county table. They should be checked against the latest Ministry of General Education and Instruction register.")

with tab_health:
    st.subheader("Primary healthcare infrastructure")
    st.info("The project’s facility inventory lists 23 PHCCs and 85 PHCUs (108 in total). The county distribution below is counted from the names in that inventory.")
    if not health.empty:
        x1,x2,x3 = st.columns(3)
        x1.metric("PHCCs", fmt(health["PHCCs"].sum()))
        x2.metric("PHCUs", fmt(health["PHCUs"].sum()))
        x3.metric("Total listed facilities", fmt(health["PHCCs"].sum()+health["PHCUs"].sum()))
        hlong = health.melt(id_vars="County", var_name="Facility type", value_name="Count")
        fig = px.bar(hlong, x="County", y="Count", color="Facility type", barmode="stack",
                     text="Count", template="plotly_white")
        fig.update_layout(height=440, xaxis_title="", yaxis_title="Facilities listed")
        st.plotly_chart(fig, use_container_width=True)
        st.dataframe(health, use_container_width=True, hide_index=True)
        csv_download(health, "⬇️ Download healthcare summary", "warrap_health_facilities_summary.csv")
    else:
        st.info("Select at least one county in the sidebar.")
    st.markdown("#### Referral hospital directory (as supplied)")
    referrals = REFERRALS[REFERRALS["County"].isin(selected_counties)]
    st.dataframe(referrals, use_container_width=True, hide_index=True)
    st.caption("Listing a facility does not confirm that it is open, staffed, supplied or accessible. Confirm functionality with the State Ministry of Health / HMIS before operational decisions.")

with tab_explorer:
    st.subheader("Download and inspect the underlying tables")
    datasets = {
        "Population": POPULATION,
        "Education": EDUCATION,
        "Healthcare summary": HEALTH,
        "Referral hospitals": REFERRALS,
    }
    choice = st.selectbox("Choose a dataset", list(datasets))
    chosen = datasets[choice]
    st.dataframe(chosen, use_container_width=True, hide_index=True)
    csv_download(chosen, f"⬇️ Download {choice.lower()} CSV", f"warrap_{choice.lower().replace(' ','_')}.csv")
    st.divider()
    st.markdown("#### Upload a revised population CSV for a temporary analysis")
    st.caption("Expected columns: County, Population. Uploaded data are used only in this browser session and are not saved back to GitHub.")
    upload = st.file_uploader("Upload population CSV", type=["csv"], key="population_upload")
    if upload is not None:
        try:
            incoming = pd.read_csv(upload)
            ok, message = validate_population(incoming)
            if not ok:
                st.error(message)
            else:
                incoming["County"] = incoming["County"].astype(str).str.strip()
                incoming = incoming[incoming["County"].isin(COUNTIES)]
                st.success(f"Loaded {len(incoming)} county rows for this session.")
                st.metric("Uploaded population total", fmt(incoming["Population"].sum()))
                fig = px.bar(incoming, x="County", y="Population", color="County", text="Population", template="plotly_white")
                st.plotly_chart(fig, use_container_width=True)
                csv_download(incoming, "⬇️ Download validated upload", "validated_population_upload.csv")
        except Exception as exc:
            st.error(f"Could not read this CSV: {exc}")


with tab_manager:
    st.subheader("Indicator data manager")
    st.write("Add verified county-level indicators such as agriculture, livestock, nutrition, food security, rainfall or climate observations. This module does not invent missing statistics.")
    st.info("Uploads are temporary for this browser session. For permanent multi-user publishing, connect a secure database and establish an authorised review workflow.")
    template = pd.DataFrame(columns=["County", "Indicator", "Value", "Unit", "Reporting Period", "Source", "Source URL"])
    st.download_button("⬇️ Download indicator CSV template", template.to_csv(index=False).encode("utf-8"),
                       file_name="warrap_indicator_data_template.csv", mime="text/csv")
    st.markdown("**Required columns:** County, Indicator, Value, Unit, Reporting Period, Source, Source URL")
    indicator_file = st.file_uploader("Upload verified indicator CSV", type=["csv"], key="indicator_upload")
    if indicator_file is not None:
        try:
            raw = pd.read_csv(indicator_file)
            required = ["County", "Indicator", "Value", "Unit", "Reporting Period", "Source", "Source URL"]
            missing = [c for c in required if c not in raw.columns]
            if missing:
                st.error("Missing required columns: " + ", ".join(missing))
            else:
                raw["County"] = raw["County"].astype(str).str.strip()
                raw["Indicator"] = raw["Indicator"].astype(str).str.strip()
                raw["Value"] = pd.to_numeric(raw["Value"], errors="coerce")
                valid = raw[
                    raw["County"].isin(COUNTIES)
                    & raw["Indicator"].ne("")
                    & raw["Value"].notna()
                    & raw["Unit"].notna()
                    & raw["Reporting Period"].notna()
                    & raw["Source"].notna()
                ].copy()
                rejected = len(raw) - len(valid)
                if valid.empty:
                    st.error("No valid rows found. Check county names, numeric values and required metadata.")
                else:
                    st.success(f"Validated {len(valid)} rows. {rejected} row(s) were excluded.")
                    st.caption("Every published indicator should have a traceable source, unit and reporting period.")
                    county_filter = st.multiselect("Filter uploaded data by county", COUNTIES, default=selected_counties, key="indicator_counties")
                    view = valid[valid["County"].isin(county_filter)]
                    indicator_options = sorted(view["Indicator"].unique().tolist())
                    if indicator_options:
                        chosen_indicator = st.selectbox("Indicator to chart", indicator_options)
                        chart_data = view[view["Indicator"] == chosen_indicator]
                        fig = px.bar(chart_data, x="County", y="Value", color="County", text="Value",
                                     hover_data=["Unit", "Reporting Period", "Source"], template="plotly_white",
                                     title=f"{chosen_indicator} by county")
                        fig.update_layout(showlegend=False, height=420)
                        st.plotly_chart(fig, use_container_width=True)
                    st.dataframe(view, use_container_width=True, hide_index=True)
                    st.download_button("⬇️ Download validated indicator data", view.to_csv(index=False).encode("utf-8"),
                                       file_name="warrap_validated_indicators.csv", mime="text/csv")
                    st.session_state["validated_indicators"] = valid
                    if rejected:
                        st.warning("Some rows were excluded because of invalid county names, missing metadata or non-numeric values.")
        except Exception as exc:
            st.error(f"Could not process this file: {exc}")
    st.divider()
    st.markdown("#### Export a PDF dashboard report")
    st.write("Generate a PDF snapshot using the county filters currently selected in the sidebar.")
    try:
        report = make_pdf_report(pop, edu, health, st.session_state.get("validated_indicators"))
        st.download_button("⬇️ Download filtered PDF report", report,
                           file_name="warrap_state_dashboard_report.pdf", mime="application/pdf",
                           use_container_width=True)
    except Exception as exc:
        st.error(f"PDF report generation is unavailable: {exc}")

with tab_method:
    st.subheader("Data dictionary, provenance and limitations")
    st.markdown("""
**Geographic scope:** Warrap State, represented here by six counties: Gogrial East, Gogrial West, Tonj East, Tonj North, Tonj South and Twic.

**Population:** County figures are retained from the project’s original table. Their sum is 1,696,671, which rounds to approximately 1.7 million. The source year, projection vintage and county allocation method are not recorded in the repository; therefore the figures are not labelled as a current census count.

**Education:** Counts are retained from the original county table: primary schools, secondary schools, CEC centres and TVET centres. No reporting date or official register link is attached to these rows.

**Healthcare:** The PHCC/PHCU county totals are based on the project’s facility directory (23 PHCCs and 85 PHCUs). A directory entry is not proof of current functionality. Referral hospital names and locations are reproduced from the supplied project data and require confirmation.

**Agriculture, livestock and climate:** The previous version displayed an estimated cattle population and numeric crop/climate “indices” without a traceable source, year, unit or calculation. Those unsupported numbers have been removed rather than presented as facts. Add validated datasets before publishing these modules.

**Interpretation:** This dashboard is descriptive. It does not establish causation, service coverage, facility readiness, school enrolment, crop yields, food security or climate risk. Do not use it as the sole basis for funding, health or emergency decisions.
""")
    st.markdown("#### Data quality checks")
    checks = pd.DataFrame([
        ["Population total", fmt(POPULATION["Population"].sum()), "County values sum to 1,696,671."],
        ["Primary schools", fmt(EDUCATION["Primary Schools"].sum()), "Matches the previously stated total of 1,286."],
        ["Secondary schools", fmt(EDUCATION["Secondary Schools"].sum()), "Matches the previously stated total of 86."],
        ["PHCC inventory", fmt(HEALTH["PHCCs"].sum()), "County summary adds to 23."],
        ["PHCU inventory", fmt(HEALTH["PHCUs"].sum()), "County summary adds to 85."],
        ["All primary facilities", fmt(HEALTH["PHCCs"].sum()+HEALTH["PHCUs"].sum()), "23 + 85 = 108."],
    ], columns=["Check", "Computed value", "Validation"])
    st.dataframe(checks, use_container_width=True, hide_index=True)
    csv_download(checks, "⬇️ Download data quality checks", "warrap_data_quality_checks.csv")

st.divider()
st.markdown("**Warrap State Integrated Data Observatory** · Built with Streamlit, Pandas and Plotly")
st.caption("For research and planning support. Verify source documents, reporting periods and operational status before making decisions.")
