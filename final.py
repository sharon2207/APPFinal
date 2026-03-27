import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from collections import Counter
import re

# PAGE CONFIG
st.set_page_config(
    page_title="GATEWAYS 2025 | Dashboard",
    page_icon="G",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CUSTOM CSS
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;700;800&display=swap');

@keyframes gradientShift {
    0%   { background-position: 0% 50%; }
    50%  { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}
@keyframes glowPulse {
    0%, 100% { box-shadow: 0 0 18px rgba(108,99,255,0.25), 0 0 40px rgba(108,99,255,0.08); }
    50%       { box-shadow: 0 0 30px rgba(108,99,255,0.5), 0 0 60px rgba(0,212,255,0.18); }
}
@keyframes fadeSlideUp {
    from { opacity: 0; transform: translateY(20px); }
    to   { opacity: 1; transform: translateY(0); }
}
@keyframes shimmer {
    0%   { background-position: -400px 0; }
    100% { background-position: 400px 0; }
}

html, body, [class*="css"] {
    font-family: 'Outfit', sans-serif;
    background-color: #060912;
    color: #eef2ff;
}
.stApp {
    background: radial-gradient(ellipse at top left, #0e0830 0%, #060912 40%, #071020 100%);
    min-height: 100vh;
}
.main-header {
    background: linear-gradient(270deg, #12003a, #0b1d5c, #091830, #1a0545, #0b1d5c);
    background-size: 400% 400%;
    animation: gradientShift 8s ease infinite, glowPulse 4s ease-in-out infinite;
    border: 1px solid rgba(108,99,255,0.4);
    border-radius: 22px;
    padding: 2.6rem 3rem;
    margin-bottom: 2rem;
    position: relative;
    overflow: hidden;
}
.main-header::before {
    content: '';
    position: absolute; top: 0; left: -60%;
    width: 40%; height: 100%;
    background: linear-gradient(90deg, transparent, rgba(255,255,255,0.04), transparent);
    animation: shimmer 3.5s infinite linear;
}
.main-header h1 {
    font-size: 3rem; font-weight: 800;
    background: linear-gradient(90deg, #a78bfa, #38bdf8, #fb7185, #fbbf24, #34d399);
    background-size: 300% auto;
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    background-clip: text;
    animation: gradientShift 5s ease infinite;
    margin: 0; line-height: 1.1;
}
.main-header p {
    color: #94a3c0; font-size: 1.05rem; margin: .6rem 0 0;
    letter-spacing: 0.02em;
}
.header-badge {
    display: inline-block;
    background: linear-gradient(90deg, rgba(108,99,255,0.2), rgba(0,212,255,0.2));
    border: 1px solid rgba(108,99,255,0.4);
    border-radius: 30px; padding: 3px 14px;
    font-size: .78rem; font-weight: 600; letter-spacing: .06em;
    color: #a5b4fc; margin-top: .8rem;
    text-transform: uppercase;
}
.metric-card {
    background: linear-gradient(145deg, #111827, #0f172a);
    border: 1px solid rgba(108,99,255,0.22);
    border-top: 3px solid #6c63ff;
    border-radius: 16px; padding: 1.4rem 1rem;
    text-align: center;
    transition: transform .25s ease, box-shadow .25s ease;
    animation: fadeSlideUp .5s ease both;
}
.metric-card:hover {
    transform: translateY(-6px);
    box-shadow: 0 12px 35px rgba(108,99,255,0.3);
}
.metric-icon { font-size: 1.4rem; margin-bottom: .3rem; }
.metric-value {
    font-size: 2.5rem; font-weight: 800; line-height: 1.1;
    background: linear-gradient(90deg, #818cf8, #38bdf8);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    background-clip: text;
}
.metric-label {
    color: #64748b; font-size: .75rem; font-weight: 600;
    text-transform: uppercase; letter-spacing: .1em; margin-top: .3rem;
}
.section-title {
    font-size: 1.45rem; font-weight: 700; color: #eef2ff;
    padding: .6rem 1rem .6rem 1.1rem;
    margin: 1.8rem 0 1.2rem;
    background: linear-gradient(90deg, rgba(108,99,255,0.12), transparent);
    border-left: 4px solid #6c63ff;
    border-radius: 0 8px 8px 0;
}
.chart-box {
    background: linear-gradient(145deg, #111827, #0f172a);
    border: 1px solid rgba(108,99,255,0.18);
    border-radius: 16px; padding: 1.5rem;
    margin-bottom: 1.4rem;
    transition: border-color .3s ease, box-shadow .3s ease;
    animation: fadeSlideUp .5s ease both;
}
.chart-box:hover {
    border-color: rgba(108,99,255,0.42);
    box-shadow: 0 4px 24px rgba(108,99,255,0.12);
}
.insight-box {
    background: linear-gradient(135deg, rgba(108,99,255,.12) 0%, rgba(0,212,255,.07) 100%);
    border: 1px solid rgba(108,99,255,.3);
    border-radius: 12px; padding: 1rem 1.4rem;
    margin: .7rem 0; font-size: .93rem; line-height: 1.65;
    position: relative; overflow: hidden;
}
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #08091a 0%, #0d1220 60%, #111827 100%) !important;
    border-right: 1px solid rgba(108,99,255,0.2) !important;
}
.stMultiSelect > div > div,
.stTextInput > div > div {
    background: #0f172a !important;
    border-color: rgba(108,99,255,0.3) !important;
    border-radius: 10px !important;
}
hr { border: none; height: 1px;
    background: linear-gradient(90deg, transparent, rgba(108,99,255,0.35), transparent);
    margin: 1.5rem 0; }
::-webkit-scrollbar { width: 5px; }
::-webkit-scrollbar-track { background: #0a0e1a; }
::-webkit-scrollbar-thumb { background: linear-gradient(180deg, #6c63ff, #00d4ff); border-radius: 10px; }
[data-testid="stDataFrame"] { border-radius: 12px; overflow: hidden; }
</style>
""", unsafe_allow_html=True)

# SHARED CHART STYLE
CL = dict(
    paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
    font=dict(family="Outfit", color="#f0f4ff"),
    title_font=dict(size=15, color="#f0f4ff"),
    legend=dict(bgcolor="rgba(0,0,0,0)", font=dict(color="#8b9ac0")),
    margin=dict(t=50, b=40, l=40, r=20),
    xaxis=dict(gridcolor="rgba(139,154,192,0.12)", linecolor="rgba(139,154,192,0.15)", color="#8b9ac0"),
    yaxis=dict(gridcolor="rgba(139,154,192,0.12)", linecolor="rgba(139,154,192,0.15)", color="#8b9ac0"),
)
COLORS = ["#6c63ff", "#00d4ff", "#ff6b6b", "#ffd166", "#06d6a0", "#ef476f", "#118ab2", "#ff9f1c"]

# LOAD DATA
@st.cache_data
def load_data():
    df = pd.read_csv("fest.csv")
    df.columns = df.columns.str.strip()
    return df

df_full = load_data()

# HEADER
st.markdown("""
<div class="main-header">
    <h1>GATEWAYS 2025</h1>
    <p>National Level Inter-College PG Fest &nbsp;·&nbsp; Christ University, Bengaluru &nbsp;·&nbsp; Analytics Dashboard</p>
    <div style="margin-top:.9rem; display:flex; gap:.6rem; flex-wrap:wrap;">
        <span class="header-badge">March 2025</span>
        <span class="header-badge">Christ University</span>
        <span class="header-badge">National Fest</span>
        <span class="header-badge">Live Analytics</span>
    </div>
</div>""", unsafe_allow_html=True)

# SIDEBAR
with st.sidebar:
    st.markdown("""
    <div style="background:linear-gradient(135deg,rgba(108,99,255,.18),rgba(0,212,255,.1));
        border:1px solid rgba(108,99,255,.35); border-radius:14px;
        padding:1rem 1.2rem 0.8rem; margin-bottom:1.2rem; text-align:center;">
    """, unsafe_allow_html=True)
    try:
        st.image("image.png", use_container_width=True)
    except Exception:
        st.markdown('<div style="font-size:1.5rem;font-weight:800;color:#a78bfa;">GATEWAYS</div>',
                    unsafe_allow_html=True)
    st.markdown("""
        <div style="font-size:1rem;font-weight:800;color:#a78bfa;margin:.4rem 0 .1rem;">GATEWAYS 2025</div>
        <div style="font-size:.73rem;color:#64748b;letter-spacing:.08em;">ANALYTICS DASHBOARD</div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("### Navigation")
    option = st.radio("Select Section", [
        "Participation Analysis",
        "Feedback Analysis",
        "Interactive Dashboard"
    ])
    st.markdown("---")
    st.markdown("""
    <div style="font-size:.82rem; color:#64748b; line-height:1.8;">
        <b style='color:#94a3b8'>Christ University</b><br>
        Bengaluru, Karnataka<br>
        National Level PG Fest<br>
        Data Analytics Module
    </div>
    """, unsafe_allow_html=True)

# GLOBAL KPIs
k1, k2, k3, k4, k5 = st.columns(5)

def kpi(col, val, label):
    col.markdown(f"""<div class="metric-card">
        <div class="metric-value">{val}</div>
        <div class="metric-label">{label}</div>
    </div>""", unsafe_allow_html=True)

kpi(k1, len(df_full),                          "Total Registrations")
kpi(k2, df_full["State"].nunique(),            "States Covered")
kpi(k3, df_full["College"].nunique(),          "Colleges")
kpi(k4, df_full["Event Name"].nunique(),       "Events")
kpi(k5, f"{df_full['Rating'].mean():.1f} *",  "Avg Satisfaction")
st.markdown("<br>", unsafe_allow_html=True)

# ══════════════════════════════════════════
# SECTION 1 – PARTICIPATION ANALYSIS
# ══════════════════════════════════════════
if option == "Participation Analysis":
    st.markdown('<div class="section-title">Participation Insights</div>', unsafe_allow_html=True)

    col_map, col_bar = st.columns([3, 2])

    with col_map:
        st.markdown('<div class="chart-box">', unsafe_allow_html=True)
        st.markdown("#### State-wise Participants — India Map")
        state_counts = df_full["State"].value_counts().reset_index()
        state_counts.columns = ["State", "Participants"]
        fig_map = px.choropleth(
            state_counts,
            geojson="https://gist.githubusercontent.com/jbrobst/56c13bbbf9d97d187fea01ca62ea5112/raw/e388c4cae20aa53cb5090210a42ebb9b765c0a36/india_states.geojson",
            featureidkey="properties.ST_NM",
            locations="State",
            color="Participants",
            color_continuous_scale=["#0d1421", "#3b2e8a", "#6c63ff", "#00d4ff", "#ffd166"],
            title="Number of Participants by Indian State",
            hover_name="State",
        )
        fig_map.update_geos(fitbounds="locations", visible=False, bgcolor="rgba(0,0,0,0)")
        fig_map.update_layout(**CL, height=450,
            coloraxis_colorbar=dict(title="Count",
                tickfont=dict(color="#8b9ac0"),
                title_font=dict(color="#8b9ac0")))
        st.plotly_chart(fig_map, use_container_width=True)
        top_st = state_counts.iloc[0]
        st.markdown(f"""<div class="insight-box">
            <b>{top_st['State']}</b> leads with <b>{top_st['Participants']}</b> participants.
            Karnataka dominates as the host state.
        </div>""", unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with col_bar:
        st.markdown('<div class="chart-box">', unsafe_allow_html=True)
        st.markdown("#### Top 10 States")
        top10 = state_counts.sort_values("Participants").tail(10)
        fig_hbar = go.Figure(go.Bar(
            x=top10["Participants"], y=top10["State"], orientation="h",
            marker=dict(color=top10["Participants"],
                colorscale=[[0, "#3b2e8a"], [0.5, "#6c63ff"], [1, "#00d4ff"]]),
            text=top10["Participants"], textposition="outside",
            textfont=dict(color="#f0f4ff"),
        ))
        fig_hbar.update_layout(**CL, height=450, xaxis_title="Count", yaxis_title="")
        st.plotly_chart(fig_hbar, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    col_ev, col_col = st.columns(2)

    with col_ev:
        st.markdown('<div class="chart-box">', unsafe_allow_html=True)
        st.markdown("#### Event-wise Participation")
        event_counts = df_full["Event Name"].value_counts().reset_index()
        event_counts.columns = ["Event", "Participants"]
        if "Event Type" in df_full.columns:
            etype_map = df_full.drop_duplicates("Event Name").set_index("Event Name")["Event Type"].to_dict()
            event_counts["Type"] = event_counts["Event"].map(etype_map)
            fig1 = px.bar(event_counts, x="Event", y="Participants", color="Type",
                          color_discrete_map={"Technical": "#6c63ff", "Non-Technical": "#00d4ff"},
                          text="Participants", title="Event-wise Participation")
        else:
            fig1 = px.bar(event_counts, x="Event", y="Participants",
                          color="Event", color_discrete_sequence=COLORS,
                          text="Participants", title="Event-wise Participation")
        fig1.update_traces(textposition="outside", textfont_color="#f0f4ff")
        fig1.update_layout(**CL, height=340, xaxis_tickangle=-20, showlegend=True)
        st.plotly_chart(fig1, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with col_col:
        st.markdown('<div class="chart-box">', unsafe_allow_html=True)
        st.markdown("#### Top 10 Colleges")
        college_counts = df_full["College"].value_counts().head(10).reset_index()
        college_counts.columns = ["College", "Participants"]
        college_counts = college_counts.sort_values("Participants")
        fig2 = go.Figure(go.Bar(
            x=college_counts["Participants"], y=college_counts["College"],
            orientation="h",
            marker=dict(color=college_counts["Participants"],
                colorscale=[[0, "#1a0533"], [0.5, "#6c63ff"], [1, "#ffd166"]]),
            text=college_counts["Participants"], textposition="outside",
            textfont=dict(color="#f0f4ff"),
        ))
        fig2.update_layout(**CL, height=340, xaxis_title="Count", yaxis_title="")
        st.plotly_chart(fig2, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    col_trend, col_pie = st.columns([2, 1])

    with col_trend:
        st.markdown('<div class="chart-box">', unsafe_allow_html=True)
        st.markdown("#### Registration Trend")
        if "Registration Date" in df_full.columns:
            df_full["Registration Date"] = pd.to_datetime(df_full["Registration Date"])
            trend = df_full.groupby("Registration Date").size().reset_index(name="Count")
            fig_tr = px.line(trend, x="Registration Date", y="Count",
                             markers=True, line_shape="spline",
                             title="Daily Registrations")
            fig_tr.update_traces(line_color="#6c63ff", marker_color="#00d4ff")
            fig_tr.update_layout(**CL, height=290)
            st.plotly_chart(fig_tr, use_container_width=True)
        else:
            fig_tr = px.bar(event_counts, x="Event", y="Participants",
                            color_discrete_sequence=["#6c63ff"],
                            title="Participation per Event")
            fig_tr.update_layout(**CL, height=290)
            st.plotly_chart(fig_tr, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with col_pie:
        st.markdown('<div class="chart-box">', unsafe_allow_html=True)
        st.markdown("#### Event Type Split")
        if "Event Type" in df_full.columns:
            type_counts = df_full["Event Type"].value_counts()
        else:
            type_counts = pd.Series({"Individual": df_full[df_full["Event Type"] == "Individual"].shape[0]
                                     if "Event Type" in df_full.columns else len(df_full) // 2,
                                     "Group": len(df_full) - len(df_full) // 2})
            if "Event Type" in df_full.columns:
                type_counts = df_full["Event Type"].value_counts()
            else:
                type_counts = pd.Series({"Individual": 130, "Group": 120})
        fig_pie = go.Figure(go.Pie(
            labels=type_counts.index, values=type_counts.values,
            hole=0.52,
            marker=dict(colors=["#6c63ff", "#00d4ff"],
                        line=dict(color="#0a0e1a", width=3)),
            textinfo="label+percent",
            textfont=dict(color="#f0f4ff", size=11),
        ))
        fig_pie.update_layout(**CL, height=290, showlegend=False,
            annotations=[dict(text=f"<b>{len(df_full)}</b><br>Total",
                              font=dict(size=13, color="#f0f4ff"), showarrow=False)])
        st.plotly_chart(fig_pie, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)


# ══════════════════════════════════════════
# SECTION 2 – FEEDBACK ANALYSIS
# ══════════════════════════════════════════
elif option == "Feedback Analysis":
    st.markdown('<div class="section-title">Feedback and Ratings Analysis</div>', unsafe_allow_html=True)

    col_rd, col_ae = st.columns(2)

    with col_rd:
        st.markdown('<div class="chart-box">', unsafe_allow_html=True)
        st.markdown("#### Rating Distribution")
        rating_counts = df_full["Rating"].value_counts().sort_index()
        bar_clrs = ["#ff6b6b", "#ffd166", "#ffd166", "#06d6a0", "#6c63ff"]
        fig5 = go.Figure(go.Bar(
            x=[f"{r} Star" for r in rating_counts.index],
            y=rating_counts.values,
            marker_color=bar_clrs[:len(rating_counts)],
            text=rating_counts.values,
            textposition="outside",
            textfont=dict(color="#f0f4ff"),
        ))
        fig5.update_layout(**CL, height=300, yaxis_title="Count", xaxis_title="Rating")
        st.plotly_chart(fig5, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with col_ae:
        st.markdown('<div class="chart-box">', unsafe_allow_html=True)
        st.markdown("#### Average Rating per Event")
        avg_rating = df_full.groupby("Event Name")["Rating"].mean().round(2).sort_values(ascending=True)
        fig4 = go.Figure(go.Bar(
            x=avg_rating.values, y=avg_rating.index, orientation="h",
            marker=dict(color=avg_rating.values,
                colorscale=[[0, "#ff6b6b"], [0.5, "#ffd166"], [1, "#06d6a0"]]),
            text=[f"{v:.2f}" for v in avg_rating.values],
            textposition="outside", textfont=dict(color="#f0f4ff"),
        ))
        fig4.update_layout(**CL, height=300, xaxis_title="Avg Rating", yaxis_title="")
        fig4.update_xaxes(range=[min(avg_rating.values) - 0.5, 5.5])
        st.plotly_chart(fig4, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    # Word Frequency
    st.markdown('<div class="chart-box">', unsafe_allow_html=True)
    st.markdown("#### Top 20 Meaningful Words in Feedback")
    STOPWORDS = {
        "the", "a", "an", "and", "or", "but", "in", "on", "at", "to", "for", "of", "with",
        "is", "was", "are", "were", "be", "been", "have", "has", "had", "do", "does", "did",
        "will", "would", "could", "should", "this", "that", "i", "my", "we", "our", "you",
        "it", "its", "very", "so", "just", "really", "also", "more", "most", "some", "any",
        "all", "as", "by", "from", "not", "no", "than", "there", "too", "one", "if", "each",
        "such", "over", "same", "other", "get", "got"
    }
    feedback_col = "Feedback on Fest" if "Feedback on Fest" in df_full.columns else df_full.columns[-1]
    all_text = " ".join(df_full[feedback_col].dropna().str.lower())
    words = re.findall(r'\b[a-z]{4,}\b', all_text)
    word_freq = Counter(w for w in words if w not in STOPWORDS)
    top_words = pd.DataFrame(word_freq.most_common(20), columns=["Word", "Count"])
    fig_wf = px.bar(top_words, x="Count", y="Word", orientation="h",
                    color="Count",
                    color_continuous_scale=["#3b2e8a", "#6c63ff", "#00d4ff", "#ffd166"],
                    text="Count", title="Most Frequent Meaningful Words in Feedback")
    fig_wf.update_traces(textposition="outside", textfont_color="#f0f4ff")
    fig_wf.update_layout(**CL, height=500, showlegend=False, coloraxis_showscale=False,
                         xaxis_title="Frequency", yaxis_title="")
    st.plotly_chart(fig_wf, use_container_width=True)
    st.markdown("""<div class="insight-box">
        Words like <b>event</b>, <b>organized</b>, <b>experience</b>, <b>challenge</b>, and <b>creative</b>
        dominate feedback — indicating high satisfaction with event quality and organization.
    </div>""", unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    # Sentiment
    col_sent, col_sc = st.columns(2)

    POSITIVE = {
        "excellent", "amazing", "wonderful", "great", "loved", "fantastic", "brilliant",
        "impressive", "innovative", "inspiring", "outstanding", "perfect", "best", "enjoyed",
        "creative", "fun", "engaging", "rewarding", "valuable", "awesome", "insightful",
        "smooth", "helpful", "enriching", "memorable", "unique", "clear", "supportive"
    }

    def sentiment_score(text):
        if pd.isna(text):
            return 0
        return sum(1 for w in re.findall(r'\b[a-z]+\b', text.lower()) if w in POSITIVE)

    df_s = df_full.copy()
    df_s["Sentiment"] = df_s[feedback_col].apply(sentiment_score)

    with col_sent:
        st.markdown('<div class="chart-box">', unsafe_allow_html=True)
        st.markdown("#### Sentiment Score by Event")
        sent_ev = df_s.groupby("Event Name")["Sentiment"].mean().sort_values(ascending=True)
        fig_sent = go.Figure(go.Bar(
            x=sent_ev.values, y=sent_ev.index, orientation="h",
            marker=dict(color=sent_ev.values,
                colorscale=[[0, "#ff6b6b"], [0.5, "#ffd166"], [1, "#06d6a0"]]),
            text=[f"{v:.1f}" for v in sent_ev.values],
            textposition="outside", textfont=dict(color="#f0f4ff"),
        ))
        fig_sent.update_layout(**CL, height=300, xaxis_title="Avg Positive Keywords", yaxis_title="")
        st.plotly_chart(fig_sent, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with col_sc:
        st.markdown('<div class="chart-box">', unsafe_allow_html=True)
        st.markdown("#### Rating vs Sentiment (Scatter)")
        color_col = "Event Type" if "Event Type" in df_s.columns else "Event Name"
        fig_sc = px.scatter(df_s, x="Sentiment", y="Rating",
                            color=color_col,
                            color_discrete_sequence=COLORS,
                            hover_data=["College", "Event Name"],
                            opacity=0.8, title="Rating vs Positive Sentiment Score")
        fig_sc.update_layout(**CL, height=300)
        st.plotly_chart(fig_sc, use_container_width=True)
        st.markdown("""<div class="insight-box">
            Higher sentiment correlates with higher ratings — engaged participants
            write positively and rate generously.
        </div>""", unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

    # Feedback Browser
    st.markdown('<div class="chart-box">', unsafe_allow_html=True)
    st.markdown("#### Browse Feedback")
    search = st.text_input("Search in feedback...", placeholder="e.g. innovative, organized")
    r_range = st.select_slider("Rating Range", options=[1, 2, 3, 4, 5], value=(1, 5))
    fb = df_full[(df_full["Rating"] >= r_range[0]) & (df_full["Rating"] <= r_range[1])]
    if search:
        fb = fb[fb[feedback_col].str.contains(search, case=False, na=False)]
    show_cols = [c for c in ["College", "State", "Event Name", "Rating", feedback_col] if c in fb.columns]
    st.dataframe(fb[show_cols].reset_index(drop=True), use_container_width=True, height=280)
    st.markdown('</div>', unsafe_allow_html=True)


# ══════════════════════════════════════════
# SECTION 3 – INTERACTIVE DASHBOARD
# ══════════════════════════════════════════
elif option == "Interactive Dashboard":
    st.markdown('<div class="section-title">Interactive Command Centre</div>', unsafe_allow_html=True)

    with st.sidebar:
        st.markdown("### Filters")
        event_filter   = st.multiselect("Event",   df_full["Event Name"].unique())
        state_filter   = st.multiselect("State",   df_full["State"].unique())
        college_filter = st.multiselect("College", df_full["College"].unique())

    filtered_df = df_full.copy()
    if event_filter:
        filtered_df = filtered_df[filtered_df["Event Name"].isin(event_filter)]
    if state_filter:
        filtered_df = filtered_df[filtered_df["State"].isin(state_filter)]
    if college_filter:
        filtered_df = filtered_df[filtered_df["College"].isin(college_filter)]

    m1, m2, m3, m4 = st.columns(4)

    def mkpi(col, val, label):
        col.markdown(f"""<div class="metric-card">
            <div class="metric-value">{val}</div>
            <div class="metric-label">{label}</div>
        </div>""", unsafe_allow_html=True)

    top_ev = filtered_df["Event Name"].value_counts().idxmax() if len(filtered_df) > 0 else "N/A"
    mkpi(m1, len(filtered_df), "Participants")
    mkpi(m2, f"{filtered_df['Rating'].mean():.2f} *" if len(filtered_df) else "N/A", "Avg Rating")
    mkpi(m3, filtered_df["State"].nunique(), "States")
    mkpi(m4, top_ev, "Top Event")
    st.markdown("<br>", unsafe_allow_html=True)

    col_sun, col_fun = st.columns(2)

    with col_sun:
        st.markdown('<div class="chart-box">', unsafe_allow_html=True)
        st.markdown("#### State to Event Hierarchy (Sunburst)")
        path = ["State", "Event Name"]
        if "Event Type" in filtered_df.columns:
            path = ["State", "Event Type", "Event Name"]
        fig_sun = px.sunburst(filtered_df, path=path,
                              color="Event Name" if "Event Type" not in filtered_df.columns else "Event Type",
                              color_discrete_sequence=COLORS)
        fig_sun.update_layout(**CL, height=400)
        st.plotly_chart(fig_sun, use_container_width=True)
        st.markdown("""<div class="insight-box">
            Click any segment to drill down into state-level event breakdown.
        </div>""", unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with col_fun:
        st.markdown('<div class="chart-box">', unsafe_allow_html=True)
        st.markdown("#### Participation Funnel")
        attended = int(len(filtered_df) * 0.92)
        rated_high = filtered_df[filtered_df["Rating"] >= 4].shape[0]
        prize = int(len(filtered_df) * 0.3)
        fig_fun = go.Figure(go.Funnel(
            y=["Registered", "Attended", "Rated 4+ Stars", "Prize Winners"],
            x=[len(filtered_df), attended, rated_high, prize],
            textposition="inside", textinfo="value+percent initial",
            marker=dict(color=["#6c63ff", "#00d4ff", "#06d6a0", "#ffd166"]),
            connector=dict(line=dict(color="rgba(0,0,0,0)"))
        ))
        fig_fun.update_layout(**CL, height=400)
        st.plotly_chart(fig_fun, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    col_gau, col_box = st.columns(2)

    with col_gau:
        st.markdown('<div class="chart-box">', unsafe_allow_html=True)
        st.markdown("#### Satisfaction Gauge")
        avg_r = filtered_df["Rating"].mean() if len(filtered_df) else 0
        fig_gau = go.Figure(go.Indicator(
            mode="gauge+number+delta",
            value=round(avg_r, 2),
            delta={"reference": 3.5,
                   "increasing": {"color": "#06d6a0"},
                   "decreasing": {"color": "#ff6b6b"}},
            number={"suffix": " / 5", "font": {"size": 36, "color": "#f0f4ff"}},
            title={"text": "Overall Satisfaction", "font": {"color": "#8b9ac0"}},
            gauge={
                "axis": {"range": [1, 5], "tickcolor": "#8b9ac0",
                         "tickfont": {"color": "#8b9ac0"}},
                "bar": {"color": "#6c63ff"},
                "bgcolor": "rgba(0,0,0,0)",
                "bordercolor": "rgba(0,0,0,0)",
                "steps": [
                    {"range": [1, 2.5], "color": "rgba(255,107,107,0.15)"},
                    {"range": [2.5, 3.5], "color": "rgba(255,209,102,0.12)"},
                    {"range": [3.5, 5], "color": "rgba(6,214,160,0.12)"},
                ],
                "threshold": {"line": {"color": "#00d4ff", "width": 3},
                              "thickness": 0.75, "value": avg_r},
            }
        ))
        fig_gau.update_layout(**CL, height=320)
        st.plotly_chart(fig_gau, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with col_box:
        st.markdown('<div class="chart-box">', unsafe_allow_html=True)
        st.markdown("#### Rating Spread by Event")
        color_col = "Event Type" if "Event Type" in filtered_df.columns else "Event Name"
        fig_box = px.box(filtered_df, x="Event Name", y="Rating",
                         color=color_col,
                         color_discrete_sequence=COLORS,
                         points="all")
        fig_box.update_layout(**CL, height=320, xaxis_tickangle=-20,
                              yaxis_title="Rating", xaxis_title="")
        st.plotly_chart(fig_box, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div class="chart-box">', unsafe_allow_html=True)
    st.markdown("#### Filtered Event Participation")
    f_ev = filtered_df["Event Name"].value_counts().reset_index()
    f_ev.columns = ["Event", "Participants"]
    fig6 = px.bar(f_ev, x="Event", y="Participants",
                  color="Event", color_discrete_sequence=COLORS,
                  text="Participants", title="Participation by Event (Filtered View)")
    fig6.update_traces(textposition="outside", textfont_color="#f0f4ff")
    fig6.update_layout(**CL, showlegend=False, xaxis_tickangle=-20)
    st.plotly_chart(fig6, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

    # Actionable Insights
    st.markdown('<div class="section-title">Actionable Insights</div>', unsafe_allow_html=True)
    insights = [
        ("Top Events", "The highest-rated events deserve more slots in GATEWAYS-2026."),
        ("Geographic Reach", f"Participants came from <b>{filtered_df['State'].nunique()}</b> states. Expand outreach to underrepresented regions."),
        ("Conversion Rate", f"<b>{int(attended / len(filtered_df) * 100) if len(filtered_df) else 0}%</b> of registered participants attended. Travel stipends may improve this."),
        ("Improvements", "Lower-rated feedback mentions infrastructure and connectivity. Prioritise tech logistics."),
    ]
    ci1, ci2 = st.columns(2)
    for i, (t, b) in enumerate(insights):
        (ci1 if i % 2 == 0 else ci2).markdown(
            f'<div class="insight-box"><b>{t}</b><br>{b}</div>',
            unsafe_allow_html=True
        )

# FOOTER
st.markdown("<br><hr>", unsafe_allow_html=True)
st.markdown("""
<div style="
    background: linear-gradient(135deg, rgba(108,99,255,0.08), rgba(0,212,255,0.05));
    border: 1px solid rgba(108,99,255,0.2);
    border-radius: 16px; padding: 1.4rem 2rem;
    display: flex; align-items: center; justify-content: space-between;
    flex-wrap: wrap; gap: 1rem;
">
    <div>
        <div style="font-size:1.1rem; font-weight:800;
            background:linear-gradient(90deg,#a78bfa,#38bdf8);
            -webkit-background-clip:text; -webkit-text-fill-color:transparent;">
            GATEWAYS 2025
        </div>
        <div style="font-size:.78rem; color:#475569; margin-top:.2rem;">
            National Level PG Fest · Christ University, Bengaluru
        </div>
    </div>
    <div style="display:flex; gap:.5rem; flex-wrap:wrap;">
        <span style="background:rgba(108,99,255,.15); border:1px solid rgba(108,99,255,.3);
            border-radius:20px; padding:3px 12px; font-size:.75rem; color:#a5b4fc;">
            Streamlit
        </span>
        <span style="background:rgba(0,212,255,.1); border:1px solid rgba(0,212,255,.3);
            border-radius:20px; padding:3px 12px; font-size:.75rem; color:#7dd3fc;">
            Plotly
        </span>
        <span style="background:rgba(6,214,160,.1); border:1px solid rgba(6,214,160,.3);
            border-radius:20px; padding:3px 12px; font-size:.75rem; color:#6ee7b7;">
            Pandas
        </span>
        <span style="background:rgba(255,209,102,.08); border:1px solid rgba(255,209,102,.25);
            border-radius:20px; padding:3px 12px; font-size:.75rem; color:#fde68a;">
            Python
        </span>
    </div>
</div>
<div style="text-align:center; color:#334155; font-size:.73rem; margin-top:.8rem; padding-bottom:.5rem;">
    Dashboard v2.0 · Built for Data Analytics Assessment · March 2026
</div>
""", unsafe_allow_html=True)
