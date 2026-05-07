import streamlit as st

st.set_page_config(
    page_title="BizGraph AI",
    page_icon="⬡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ── Global CSS ──────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=DM+Sans:opsz,wght@9..40,300;400;500;600&display=swap');

/* ── Root tokens ── */
:root {
    --bg:        #0b0f1a;
    --surface:   #111827;
    --surface2:  #1a2236;
    --border:    #1f2d45;
    --accent:    #00e5ff;
    --accent2:   #7c3aed;
    --warn:      #f59e0b;
    --danger:    #ef4444;
    --success:   #22c55e;
    --text:      #e2e8f0;
    --muted:     #64748b;
    --mono:      'Space Mono', monospace;
    --sans:      'DM Sans', sans-serif;
}

/* ── Base reset ── */
html, body, [data-testid="stAppViewContainer"] {
    background: var(--bg) !important;
    font-family: var(--sans) !important;
    color: var(--text) !important;
}

[data-testid="stSidebar"] {
    background: var(--surface) !important;
    border-right: 1px solid var(--border) !important;
}

/* ── Sidebar nav items ── */
[data-testid="stSidebar"] .stRadio label {
    font-family: var(--sans) !important;
    font-size: 0.88rem !important;
    color: var(--muted) !important;
    padding: 6px 0 !important;
    cursor: pointer !important;
    transition: color .18s !important;
}
[data-testid="stSidebar"] .stRadio label:hover { color: var(--accent) !important; }

/* ── Hide default elements ── */
#MainMenu, footer, header { visibility: hidden; }
[data-testid="stDecoration"] { display: none; }

/* ── Metric cards ── */
[data-testid="metric-container"] {
    background: var(--surface) !important;
    border: 1px solid var(--border) !important;
    border-radius: 10px !important;
    padding: 20px 24px !important;
}
[data-testid="stMetricLabel"] {
    font-family: var(--mono) !important;
    font-size: 0.7rem !important;
    color: var(--muted) !important;
    text-transform: uppercase !important;
    letter-spacing: .08em !important;
}
[data-testid="stMetricValue"] {
    font-family: var(--mono) !important;
    font-size: 2rem !important;
    color: var(--accent) !important;
}

/* ── Dataframes ── */
[data-testid="stDataFrame"] {
    border: 1px solid var(--border) !important;
    border-radius: 10px !important;
    overflow: hidden !important;
}

/* ── Inputs ── */
[data-testid="stTextInput"] input,
[data-testid="stSelectbox"] select,
.stSelectbox > div > div {
    background: var(--surface2) !important;
    border: 1px solid var(--border) !important;
    border-radius: 8px !important;
    color: var(--text) !important;
    font-family: var(--sans) !important;
}

/* ── Buttons ── */
.stButton button {
    background: transparent !important;
    border: 1px solid var(--accent) !important;
    color: var(--accent) !important;
    border-radius: 6px !important;
    font-family: var(--mono) !important;
    font-size: 0.78rem !important;
    letter-spacing: .06em !important;
    transition: all .18s !important;
}
.stButton button:hover {
    background: var(--accent) !important;
    color: var(--bg) !important;
}

/* ── Alerts ── */
[data-testid="stAlert"] {
    border-radius: 8px !important;
    font-family: var(--sans) !important;
}

/* ── Expanders ── */
[data-testid="stExpander"] {
    background: var(--surface2) !important;
    border: 1px solid var(--border) !important;
    border-radius: 10px !important;
}
[data-testid="stExpander"] summary {
    font-family: var(--mono) !important;
    font-size: 0.82rem !important;
    color: var(--text) !important;
}

/* ── Section header component ── */
.section-header {
    display: flex;
    align-items: center;
    gap: 12px;
    margin: 0 0 6px;
    padding-bottom: 10px;
    border-bottom: 1px solid var(--border);
}
.section-header .icon {
    width: 32px; height: 32px;
    background: var(--accent);
    border-radius: 6px;
    display: flex; align-items: center; justify-content: center;
    color: var(--bg);
    font-size: 14px;
    flex-shrink: 0;
}
.section-header .label {
    font-family: var(--mono);
    font-size: 0.72rem;
    color: var(--muted);
    text-transform: uppercase;
    letter-spacing: .1em;
}
.section-header h2 {
    font-family: var(--sans);
    font-size: 1.25rem;
    font-weight: 600;
    color: var(--text);
    margin: 0; padding: 0;
    line-height: 1.2;
}

/* ── Resolution card ── */
.res-card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 18px 22px;
    margin-bottom: 14px;
    position: relative;
    overflow: hidden;
}
.res-card::before {
    content: '';
    position: absolute; top: 0; left: 0; bottom: 0;
    width: 3px;
}
.res-card.approved::before { background: var(--success); }
.res-card.review::before   { background: var(--warn); }
.res-card.rejected::before { background: var(--danger); }

.res-card .pair {
    font-family: var(--sans);
    font-size: 1rem;
    font-weight: 600;
    color: var(--text);
    margin-bottom: 8px;
}
.res-card .pair span {
    color: var(--accent);
    margin: 0 6px;
    font-family: var(--mono);
}
.res-card .meta {
    display: flex; gap: 20px; flex-wrap: wrap;
    font-family: var(--mono);
    font-size: 0.72rem;
    color: var(--muted);
    margin-bottom: 10px;
}
.res-card .badge {
    display: inline-block;
    padding: 3px 10px;
    border-radius: 20px;
    font-family: var(--mono);
    font-size: 0.68rem;
    font-weight: 700;
    letter-spacing: .06em;
    text-transform: uppercase;
}
.badge-approved { background: rgba(34,197,94,.15); color: var(--success); border: 1px solid rgba(34,197,94,.3); }
.badge-review   { background: rgba(245,158,11,.15); color: var(--warn);    border: 1px solid rgba(245,158,11,.3); }
.badge-rejected { background: rgba(239,68,68,.15);  color: var(--danger);  border: 1px solid rgba(239,68,68,.3); }

.res-card .evidence {
    font-family: var(--sans);
    font-size: 0.82rem;
    color: var(--muted);
    line-height: 1.55;
    margin-top: 8px;
    padding-top: 10px;
    border-top: 1px solid var(--border);
}

/* ── Status pill ── */
.status-pill {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    padding: 5px 14px;
    border-radius: 20px;
    font-family: var(--mono);
    font-size: 0.78rem;
    font-weight: 700;
}
.pill-active   { background: rgba(34,197,94,.12); color: var(--success); border: 1px solid rgba(34,197,94,.25); }
.pill-dormant  { background: rgba(245,158,11,.12); color: var(--warn);   border: 1px solid rgba(245,158,11,.25); }
.pill-closed   { background: rgba(239,68,68,.12);  color: var(--danger); border: 1px solid rgba(239,68,68,.25); }

/* ── Profile record strip ── */
.record-strip {
    background: var(--surface2);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 14px 18px;
    margin-bottom: 10px;
    display: flex; align-items: center; gap: 14px; flex-wrap: wrap;
}
.record-strip .dept-tag {
    font-family: var(--mono);
    font-size: 0.68rem;
    color: var(--bg);
    background: var(--accent2);
    padding: 2px 8px;
    border-radius: 4px;
    text-transform: uppercase;
    letter-spacing: .05em;
    flex-shrink: 0;
}
.record-strip .field { font-size: 0.82rem; color: var(--muted); }
.record-strip .value { font-size: 0.82rem; color: var(--text); font-weight: 500; }

/* ── Sidebar brand ── */
.sidebar-brand {
    padding: 0 0 20px;
    border-bottom: 1px solid var(--border);
    margin-bottom: 20px;
}
.sidebar-brand .logo {
    font-family: var(--mono);
    font-size: 1.3rem;
    font-weight: 700;
    color: var(--accent);
    letter-spacing: -.02em;
}
.sidebar-brand .tagline {
    font-size: 0.72rem;
    color: var(--muted);
    margin-top: 2px;
}

/* ── Page hero ── */
.page-hero {
    padding: 28px 0 24px;
    border-bottom: 1px solid var(--border);
    margin-bottom: 28px;
}
.page-hero .eyebrow {
    font-family: var(--mono);
    font-size: 0.68rem;
    color: var(--accent);
    text-transform: uppercase;
    letter-spacing: .12em;
    margin-bottom: 6px;
}
.page-hero h1 {
    font-family: var(--sans);
    font-size: 1.9rem;
    font-weight: 600;
    color: var(--text);
    margin: 0 0 8px;
}
.page-hero .desc {
    font-size: 0.9rem;
    color: var(--muted);
    max-width: 640px;
    line-height: 1.6;
}

/* ── Compliance chip ── */
.compliance-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
    gap: 12px;
    margin-top: 8px;
}
.compliance-chip {
    background: var(--surface2);
    border: 1px solid rgba(34,197,94,.25);
    border-radius: 8px;
    padding: 14px 18px;
    display: flex; align-items: center; gap: 10px;
    font-size: 0.85rem;
    color: var(--text);
}
.compliance-chip .dot {
    width: 8px; height: 8px;
    border-radius: 50%;
    background: var(--success);
    flex-shrink: 0;
}

/* ── Divider ── */
hr { border-color: var(--border) !important; }

/* ── Info box ── */
.info-box {
    background: rgba(0,229,255,.06);
    border: 1px solid rgba(0,229,255,.18);
    border-radius: 8px;
    padding: 14px 18px;
    font-size: 0.85rem;
    color: var(--muted);
    line-height: 1.6;
}
</style>
""", unsafe_allow_html=True)

# ── Imports ─────────────────────────────────────────────────────────────────
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from utils.matcher import generate_matches
from utils.ubid import assign_ubids
from utils.activity import classify_business

# ── Data loading (cached) ────────────────────────────────────────────────────
@st.cache_data
def load_data(file=None):
    if file:
        df = pd.read_csv(file)
    else:
        df = pd.read_csv("data/department_data.csv")
    activity_df = pd.read_csv("data/activity_data.csv")
    return df, activity_df

@st.cache_data
def process_data(df_hash, file=None):
    df, activity_df = load_data(file)
    matches_df = generate_matches(df)
    ubid_map   = assign_ubids(matches_df)
    df["UBID"] = df["record_id"].map(ubid_map)
    activity_df["status"] = activity_df["event_date"].apply(classify_business)
    return df, activity_df, matches_df

# ── Sidebar ──────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div class="sidebar-brand">
        <div class="logo">⬡ BizGraph AI</div>
        <div class="tagline">Entity Resolution & Activity Intelligence</div>
    </div>
    """, unsafe_allow_html=True)

    uploaded_file = st.file_uploader("Upload Department CSV", type=["csv"])

    st.markdown("---")
    st.markdown('<div style="font-family:var(--mono);font-size:.68rem;color:var(--muted);text-transform:uppercase;letter-spacing:.1em;margin-bottom:10px">Navigation</div>', unsafe_allow_html=True)

    page = st.radio(
        "",
        ["Overview", "Entity Resolution", "Business Lookup", "Activity Intelligence", "Compliance"],
        label_visibility="collapsed"
    )

    st.markdown("---")
    st.markdown('<div style="font-family:var(--mono);font-size:.68rem;color:var(--muted);text-transform:uppercase;letter-spacing:.1em;margin-bottom:10px">System</div>', unsafe_allow_html=True)
    st.markdown('<div style="font-size:.78rem;color:var(--muted);">Non-intrusive intelligence layer operating on existing government department systems.</div>', unsafe_allow_html=True)

# ── Load & process ────────────────────────────────────────────────────────────
df, activity_df, matches_df = process_data(id(uploaded_file), uploaded_file)

total_records  = len(df)
total_ubids    = df["UBID"].nunique()
auto_matches   = len(matches_df[matches_df["decision"] == "Auto Approved"])
review_cases   = len(matches_df[matches_df["decision"] == "Needs Review"])

# ════════════════════════════════════════════════════════════════════════════
# PAGE: OVERVIEW
# ════════════════════════════════════════════════════════════════════════════
if page == "Overview":

    st.markdown("""
    <div class="page-hero">
        <div class="eyebrow">Dashboard</div>
        <h1>Department Intelligence Overview</h1>
        <div class="desc">
            Unified view of cross-department entity resolution, UBID assignment
            and business activity signals across all ingested records.
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ── KPI row ──
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Department Records", f"{total_records:,}")
    c2.metric("UBIDs Assigned",     f"{total_ubids:,}")
    c3.metric("Auto-Linked",        f"{auto_matches:,}")
    c4.metric("Pending Review",     f"{review_cases:,}")

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Charts row ──
    ca, cb = st.columns(2)

    with ca:
        st.markdown("""
        <div class="section-header">
            <div class="icon">📊</div>
            <div><div class="label">Analytics</div><h2>Entity Decision Breakdown</h2></div>
        </div>
        """, unsafe_allow_html=True)

        decision_counts = matches_df["decision"].value_counts()
        color_map = {"Auto Approved": "#22c55e", "Needs Review": "#f59e0b", "Rejected": "#ef4444"}

        fig_bar = go.Figure(go.Bar(
            x=decision_counts.index,
            y=decision_counts.values,
            marker_color=[color_map.get(d, "#64748b") for d in decision_counts.index],
            marker_line_width=0,
        ))
        fig_bar.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color="#64748b",
            font_family="Space Mono",
            showlegend=False,
            margin=dict(l=0, r=0, t=20, b=0),
            height=260,
            xaxis=dict(showgrid=False, color="#64748b"),
            yaxis=dict(showgrid=True, gridcolor="#1f2d45", color="#64748b"),
        )
        st.plotly_chart(fig_bar, use_container_width=True)

    with cb:
        st.markdown("""
        <div class="section-header">
            <div class="icon">🏢</div>
            <div><div class="label">Analytics</div><h2>Activity Status Distribution</h2></div>
        </div>
        """, unsafe_allow_html=True)

        status_counts = activity_df["status"].value_counts()
        fig_pie = px.pie(
            values=status_counts.values,
            names=status_counts.index,
            color=status_counts.index,
            color_discrete_map={"Active": "#22c55e", "Dormant": "#f59e0b", "Closed": "#ef4444"},
            hole=0.55,
        )
        fig_pie.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            font_color="#64748b",
            font_family="Space Mono",
            legend=dict(bgcolor="rgba(0,0,0,0)"),
            margin=dict(l=0, r=0, t=20, b=0),
            height=260,
        )
        fig_pie.update_traces(textfont_color="#e2e8f0")
        st.plotly_chart(fig_pie, use_container_width=True)

    # ── Raw records ──
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("""
    <div class="section-header">
        <div class="icon">🗂</div>
        <div><div class="label">Source Data</div><h2>Department System Records</h2></div>
    </div>
    <p style="font-size:.85rem;color:var(--muted);margin:8px 0 14px;">
        Records ingested from multiple government department systems.
        Business identifiers and formatting vary across source systems.
    </p>
    """, unsafe_allow_html=True)
    st.dataframe(df, use_container_width=True, height=320)


# ════════════════════════════════════════════════════════════════════════════
# PAGE: ENTITY RESOLUTION
# ════════════════════════════════════════════════════════════════════════════
elif page == "Entity Resolution":

    st.markdown("""
    <div class="page-hero">
        <div class="eyebrow">Engine</div>
        <h1>Entity Resolution</h1>
        <div class="desc">
            Cross-department records evaluated using GSTIN, PAN, business name
            similarity and address signals to produce explainable, confidence-scored
            linkage decisions.
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Filter controls
    fc1, fc2 = st.columns([3, 1])
    with fc1:
        filter_decision = st.selectbox(
            "Filter by Decision",
            ["All", "Auto Approved", "Needs Review", "Rejected"],
        )

    display_df = matches_df if filter_decision == "All" else matches_df[matches_df["decision"] == filter_decision]

    st.markdown(f'<div style="font-family:var(--mono);font-size:.72rem;color:var(--muted);margin:6px 0 18px;">{len(display_df)} match pairs</div>', unsafe_allow_html=True)

    for _, row in display_df.iterrows():
        decision = row["decision"]
        if decision == "Auto Approved":
            cls, badge = "approved", '<span class="badge badge-approved">Auto Approved</span>'
        elif decision == "Needs Review":
            cls, badge = "review",   '<span class="badge badge-review">Needs Review</span>'
        else:
            cls, badge = "rejected", '<span class="badge badge-rejected">Rejected</span>'

        st.markdown(f"""
        <div class="res-card {cls}">
            <div class="pair">{row['business_1']}<span>↔</span>{row['business_2']}</div>
            <div class="meta">
                <span>Confidence: <b style="color:var(--text)">{row['score']}</b></span>
                {badge}
            </div>
            <div class="evidence">
                <b style="color:var(--text);font-size:.75rem;font-family:var(--mono);text-transform:uppercase;letter-spacing:.06em;">Evidence</b><br>
                {row['reasons']}
            </div>
        </div>
        """, unsafe_allow_html=True)

    # ── Human Review Workflow ──
    review_df = matches_df[matches_df["decision"] == "Needs Review"]
    if len(review_df) > 0:
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("""
        <div class="section-header">
            <div class="icon">👤</div>
            <div><div class="label">Workflow</div><h2>Human Review Queue</h2></div>
        </div>
        <p style="font-size:.85rem;color:var(--muted);margin:8px 0 16px;">
            Ambiguous matches are held here until a reviewer validates or rejects the linkage decision.
        </p>
        """, unsafe_allow_html=True)

        for idx, row in review_df.iterrows():
            with st.expander(f"⚠  {row['business_1']}  ↔  {row['business_2']}  — Score: {row['score']}"):
                st.markdown(f'<div class="info-box">{row["reasons"]}</div>', unsafe_allow_html=True)
                st.markdown("<br>", unsafe_allow_html=True)
                col1, col2, _ = st.columns([1, 1, 2])
                with col1:
                    if st.button("✓  Approve Merge", key=f"a{idx}"):
                        st.success("Linkage approved — UBID can be safely committed.")
                with col2:
                    if st.button("✕  Reject Merge", key=f"r{idx}"):
                        st.error("Linkage rejected — records remain separate.")


# ════════════════════════════════════════════════════════════════════════════
# PAGE: BUSINESS LOOKUP
# ════════════════════════════════════════════════════════════════════════════
elif page == "Business Lookup":

    st.markdown("""
    <div class="page-hero">
        <div class="eyebrow">Directory</div>
        <h1>Unified Business Lookup</h1>
        <div class="desc">
            Search by business name, GSTIN, PAN or department record ID to
            retrieve the unified business profile and linked activity status.
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ── Search ──
    search = st.text_input("Search across all fields", placeholder="e.g. GSTIN, PAN, business name, record ID…")

    if search:
        result = df[df.astype(str).apply(lambda x: x.str.contains(search, case=False)).any(axis=1)]
        st.markdown(f'<div style="font-family:var(--mono);font-size:.72rem;color:var(--muted);margin:6px 0 12px;">{len(result)} record(s) matched</div>', unsafe_allow_html=True)
        st.dataframe(result, use_container_width=True)
    else:
        st.markdown('<div style="font-size:.85rem;color:var(--muted);">Enter a search term above to filter records.</div>', unsafe_allow_html=True)

    # ── UBID Profile Viewer ──
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("""
    <div class="section-header">
        <div class="icon">🪪</div>
        <div><div class="label">Profile</div><h2>Unified Business Profile</h2></div>
    </div>
    """, unsafe_allow_html=True)

    available_ubids = df["UBID"].dropna().unique()

    if len(available_ubids) == 0:
        st.warning("No UBIDs available.")
    else:
        selected_ubid = st.selectbox("Select UBID", available_ubids)
        profile = df[df["UBID"] == selected_ubid]

        st.markdown(f"""
        <div style="font-family:var(--mono);font-size:.72rem;color:var(--muted);
                    text-transform:uppercase;letter-spacing:.1em;margin:16px 0 10px;">
            {selected_ubid} — {len(profile)} linked record(s)
        </div>
        """, unsafe_allow_html=True)

        for _, rec in profile.iterrows():
            cols = rec.index.tolist()
            fields_html = "".join([
                f'<span class="field">{c}:</span> <span class="value">{rec[c]}</span>&nbsp;&nbsp;&nbsp;'
                for c in cols if c not in ("UBID", "record_id")
            ])
            dept = rec.get("department", rec.get("source", "DEPT"))
            st.markdown(f"""
            <div class="record-strip">
                <span class="dept-tag">{dept}</span>
                {fields_html}
            </div>
            """, unsafe_allow_html=True)

        # Activity for selected UBID
        linked_activity = activity_df[activity_df["ubid"] == selected_ubid]

        if len(linked_activity) > 0:
            latest_status = linked_activity.iloc[-1]["status"]
            pill_cls = {"Active": "pill-active", "Dormant": "pill-dormant"}.get(latest_status, "pill-closed")
            dot = {"Active": "🟢", "Dormant": "🟡"}.get(latest_status, "🔴")

            st.markdown(f"""
            <div style="margin:18px 0 12px;">
                <span class="status-pill {pill_cls}">{dot} {latest_status}</span>
                &nbsp;<span style="font-family:var(--mono);font-size:.7rem;color:var(--muted);">current activity status</span>
            </div>
            """, unsafe_allow_html=True)

            st.markdown("""
            <div class="section-header" style="margin-top:8px">
                <div class="icon">📅</div>
                <div><div class="label">Timeline</div><h2>Activity Evidence</h2></div>
            </div>
            """, unsafe_allow_html=True)
            st.dataframe(linked_activity, use_container_width=True)
        else:
            st.info("No linked activity signals found for this UBID.")

    # ── Pincode Query ──
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("""
    <div class="section-header">
        <div class="icon">📍</div>
        <div><div class="label">Geo Filter</div><h2>Query by Pincode</h2></div>
    </div>
    """, unsafe_allow_html=True)

    if "pincode" in df.columns:
        pincode_input = st.text_input("Enter Pincode", placeholder="e.g. 560058")
        if pincode_input:
            try:
                pc = int(pincode_input)
                geo_result = df[df["pincode"] == pc]
                st.markdown(f'<div style="font-family:var(--mono);font-size:.72rem;color:var(--muted);margin:6px 0 10px;">{len(geo_result)} record(s) in pincode {pc}</div>', unsafe_allow_html=True)
                st.dataframe(geo_result, use_container_width=True)
            except ValueError:
                st.warning("Please enter a valid numeric pincode.")
    else:
        st.markdown('<div style="font-size:.85rem;color:var(--muted);">Pincode column not found in dataset.</div>', unsafe_allow_html=True)


# ════════════════════════════════════════════════════════════════════════════
# PAGE: ACTIVITY INTELLIGENCE
# ════════════════════════════════════════════════════════════════════════════
elif page == "Activity Intelligence":

    st.markdown("""
    <div class="page-hero">
        <div class="eyebrow">Intelligence</div>
        <h1>Business Activity Intelligence</h1>
        <div class="desc">
            Activity status inferred from inspection, renewal and compliance
            event streams. Query the unified dataset by activity state.
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ── Status KPIs ──
    status_counts = activity_df["status"].value_counts()
    k1, k2, k3 = st.columns(3)
    k1.metric("Active",  int(status_counts.get("Active",  0)))
    k2.metric("Dormant", int(status_counts.get("Dormant", 0)))
    k3.metric("Closed",  int(status_counts.get("Closed",  0)))

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Charts ──
    cha, chb = st.columns(2)

    with cha:
        st.markdown("""
        <div class="section-header">
            <div class="icon">🥧</div>
            <div><div class="label">Distribution</div><h2>Status Breakdown</h2></div>
        </div>
        """, unsafe_allow_html=True)

        fig_pie2 = px.pie(
            values=status_counts.values,
            names=status_counts.index,
            color=status_counts.index,
            color_discrete_map={"Active": "#22c55e", "Dormant": "#f59e0b", "Closed": "#ef4444"},
            hole=0.5,
        )
        fig_pie2.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            font_color="#64748b",
            font_family="Space Mono",
            legend=dict(bgcolor="rgba(0,0,0,0)"),
            margin=dict(l=0, r=0, t=20, b=0),
            height=280,
        )
        fig_pie2.update_traces(textfont_color="#e2e8f0")
        st.plotly_chart(fig_pie2, use_container_width=True)

    with chb:
        st.markdown("""
        <div class="section-header">
            <div class="icon">📈</div>
            <div><div class="label">Trend</div><h2>Events Over Time</h2></div>
        </div>
        """, unsafe_allow_html=True)

        if "event_date" in activity_df.columns:
            ts = activity_df.copy()
            ts["event_date"] = pd.to_datetime(ts["event_date"], errors="coerce")
            ts = ts.dropna(subset=["event_date"])
            ts_grouped = ts.groupby(ts["event_date"].dt.to_period("M")).size().reset_index()
            ts_grouped.columns = ["period", "count"]
            ts_grouped["period"] = ts_grouped["period"].astype(str)

            fig_line = go.Figure(go.Scatter(
                x=ts_grouped["period"],
                y=ts_grouped["count"],
                mode="lines+markers",
                line=dict(color="#00e5ff", width=2),
                marker=dict(color="#00e5ff", size=5),
                fill="tozeroy",
                fillcolor="rgba(0,229,255,0.05)",
            ))
            fig_line.update_layout(
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font_color="#64748b",
                font_family="Space Mono",
                showlegend=False,
                margin=dict(l=0, r=0, t=20, b=0),
                height=280,
                xaxis=dict(showgrid=False, color="#64748b"),
                yaxis=dict(showgrid=True, gridcolor="#1f2d45", color="#64748b"),
            )
            st.plotly_chart(fig_line, use_container_width=True)
        else:
            st.info("Event date column not available for trend chart.")

    # ── Query engine ──
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("""
    <div class="section-header">
        <div class="icon">⚡</div>
        <div><div class="label">Query Engine</div><h2>Filter by Activity Status</h2></div>
    </div>
    """, unsafe_allow_html=True)

    query_option = st.selectbox(
        "Select status to query",
        ["Active Businesses", "Dormant Businesses", "Closed Businesses"],
    )

    status_map = {
        "Active Businesses":  "Active",
        "Dormant Businesses": "Dormant",
        "Closed Businesses":  "Closed",
    }
    filtered = activity_df[activity_df["status"] == status_map[query_option]]

    st.markdown(f'<div style="font-family:var(--mono);font-size:.72rem;color:var(--muted);margin:6px 0 10px;">{len(filtered)} record(s)</div>', unsafe_allow_html=True)
    st.dataframe(filtered, use_container_width=True, height=340)


# ════════════════════════════════════════════════════════════════════════════
# PAGE: COMPLIANCE
# ════════════════════════════════════════════════════════════════════════════
elif page == "Compliance":

    st.markdown("""
    <div class="page-hero">
        <div class="eyebrow">Governance</div>
        <h1>Compliance &amp; Constraints</h1>
        <div class="desc">
            BizGraph AI is designed to operate as a non-intrusive intelligence
            layer on existing government department systems with full explainability
            and auditability.
        </div>
    </div>
    """, unsafe_allow_html=True)

    compliance_items = [
        "No source department systems are modified",
        "Supports synthetic and scrambled datasets",
        "Every decision is explainable and reversible",
        "Human reviewer validation for ambiguous matches",
        "No hosted LLM processing on raw sensitive data",
        "UBID linkage is non-destructive and auditable",
        "Original record schemas remain untouched",
        "Activity inference is rule-based and transparent",
    ]

    chips_html = "".join([
        f'<div class="compliance-chip"><div class="dot"></div>{item}</div>'
        for item in compliance_items
    ])

    st.markdown(f'<div class="compliance-grid">{chips_html}</div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("""
    <div class="section-header">
        <div class="icon">ℹ</div>
        <div><div class="label">Architecture</div><h2>System Design Principles</h2></div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="info-box">
        BizGraph AI operates as a <b style="color:var(--text)">read-only intelligence overlay</b> on top of
        existing government department systems. No migration or schema modification is required.
        All entity resolution decisions are confidence-scored, evidence-backed, and routable to
        human reviewers. UBID assignment is additive — original record identifiers are preserved.
        The system supports full audit trails and rollback of any linkage decision.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("""
    <div class="section-header">
        <div class="icon">📋</div>
        <div><div class="label">Session</div><h2>Processing Summary</h2></div>
    </div>
    """, unsafe_allow_html=True)

    s1, s2, s3, s4 = st.columns(4)
    s1.metric("Records Ingested",  f"{total_records:,}")
    s2.metric("UBIDs Generated",   f"{total_ubids:,}")
    s3.metric("Auto-Approved",     f"{auto_matches:,}")
    s4.metric("Pending Review",    f"{review_cases:,}")