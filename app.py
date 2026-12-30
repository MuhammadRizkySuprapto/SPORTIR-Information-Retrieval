
import streamlit as st
import pandas as pd
import plotly.express as px
import sys
from pathlib import Path

# ==========================================
# CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="SPORTIR | Sport News Intelligence",
    page_icon="⚽",
    layout="wide",
    initial_sidebar_state="collapsed"
)

PROJECT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(PROJECT_DIR))

import search_engine as engine

DATA_DIR = PROJECT_DIR / "data"

evaluation_df = pd.read_csv(
    f"{DATA_DIR}/hasil_evaluasi_retrieval.csv"
)

comparison_df = pd.read_csv(
    f"{DATA_DIR}/perbandingan_metode.csv"
)

dataset_df = engine.df.copy()

# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background-color: #F5F7FB;
}

.block-container {
    padding-top: 1.5rem;
    padding-bottom: 3rem;
    max-width: 1350px;
}

header {
    visibility: hidden;
}

#MainMenu {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

.brand {
    font-size: 32px;
    font-weight: 800;
    color: #2563EB;
    letter-spacing: -1.5px;
}

.brand-subtitle {
    color: #64748B;
    font-size: 11px;
    letter-spacing: 2px;
    font-weight: 600;
}

.hero {
    background: linear-gradient(120deg, #102A56, #2563EB);
    padding: 38px;
    border-radius: 18px;
    color: white;
    margin-top: 20px;
    margin-bottom: 25px;
}

.hero h1 {
    font-size: 35px;
    font-weight: 800;
    margin-bottom: 10px;
}

.hero p {
    color: #DBEAFE;
    font-size: 15px;
}

.metric-card {
    background: white;
    padding: 23px;
    border-radius: 14px;
    border: 1px solid #E5EAF2;
    min-height: 125px;
}

.metric-label {
    color: #64748B;
    font-size: 13px;
    font-weight: 600;
}

.metric-value {
    color: #172554;
    font-size: 30px;
    font-weight: 800;
    margin-top: 8px;
}

.section-title {
    color: #172554;
    font-size: 21px;
    font-weight: 800;
    margin-top: 28px;
    margin-bottom: 15px;
}


/* GLOBAL TEXT COLOR FIX */
html, body, [class*="css"] {
    color: #172554 !important;
}

.stApp {
    color: #172554 !important;
}

.stMarkdown, .stMarkdown p,
.stMarkdown li, .stCaption,
[data-testid="stMarkdownContainer"],
[data-testid="stWidgetLabel"],
[data-testid="stCaptionContainer"] {
    color: #334155 !important;
}

h1, h2, h3, h4, h5, h6 {
    color: #172554 !important;
}

label, p, span {
    color: inherit;
}

/* Input text */
.stTextInput input,
.stSelectbox div[data-baseweb="select"] {
    color: #172554 !important;
}

/* Dataframe text */
[data-testid="stDataFrame"] {
    color: #172554 !important;
}


/* ===== READABILITY IMPROVEMENT ===== */

/* Warna teks umum */
.stApp,
.stApp p,
.stApp label,
.stApp span,
.stApp li {
    color: #172554;
}

/* Hero section */
.hero,
.hero h1,
.hero p,
.hero div {
    color: #FFFFFF !important;
}

.hero p {
    color: #DBEAFE !important;
}

/* Input pencarian */
.stTextInput input,
.stTextArea textarea,
.stNumberInput input {
    background-color: #FFFFFF !important;
    color: #172554 !important;
    -webkit-text-fill-color: #172554 !important;
    caret-color: #2563EB !important;
    border: 1px solid #CBD5E1 !important;
}

/* Placeholder input */
.stTextInput input::placeholder,
.stTextArea textarea::placeholder {
    color: #64748B !important;
    -webkit-text-fill-color: #64748B !important;
    opacity: 1 !important;
}

/* Selectbox */
.stSelectbox div[data-baseweb="select"] {
    background-color: #FFFFFF !important;
    color: #172554 !important;
}

.stSelectbox div[data-baseweb="select"] * {
    color: #172554 !important;
}

/* Label widget */
[data-testid="stWidgetLabel"] p {
    color: #172554 !important;
    font-weight: 600 !important;
}

/* Caption */
.stCaption,
[data-testid="stCaptionContainer"] {
    color: #475569 !important;
}

/* Subheader dan judul */
.stApp h1,
.stApp h2,
.stApp h3,
.stApp h4 {
    color: #172554 !important;
}

/* Khusus judul hero agar tidak tertimpa aturan heading */
.stApp .hero h1 {
    color: #FFFFFF !important;
}

/* Tombol */
.stButton button,
.stLinkButton a {
    font-weight: 600 !important;
}

</style>
""", unsafe_allow_html=True)


# ==========================================

# ==========================================
# GLOBAL PLOTLY CHART THEME
# ==========================================

def apply_chart_theme(fig):

    fig.update_layout(
        font=dict(
            family="DM Sans, sans-serif",
            size=13,
            color="#172554"
        ),

        title=dict(
            font=dict(
                family="DM Sans, sans-serif",
                size=17,
                color="#172554"
            ),
            x=0.02,
            xanchor="left"
        ),

        xaxis=dict(
            title_font=dict(
                size=13,
                color="#172554"
            ),
            tickfont=dict(
                size=12,
                color="#334155"
            ),
            showgrid=False,
            linecolor="#CBD5E1",
            zerolinecolor="#CBD5E1"
        ),

        yaxis=dict(
            title_font=dict(
                size=13,
                color="#172554"
            ),
            tickfont=dict(
                size=12,
                color="#334155"
            ),
            gridcolor="#E2E8F0",
            linecolor="#CBD5E1",
            zerolinecolor="#CBD5E1"
        ),

        legend=dict(
            font=dict(
                size=12,
                color="#172554"
            )
        ),

        hoverlabel=dict(
            bgcolor="#FFFFFF",
            font=dict(
                color="#172554",
                size=13
            )
        ),

        plot_bgcolor="#FFFFFF",
        paper_bgcolor="#FFFFFF"
    )

    fig.update_traces(
        textfont=dict(
            color="#172554",
            size=12
        )
    )

    return fig


# HEADER
# ==========================================

st.markdown("""
<div style="display:flex;align-items:center;gap:13px;">
    <div style="font-size:35px;">⚽</div>
    <div>
        <div class="brand">SPORTIR</div>
        <div class="brand-subtitle">
            SPORT NEWS INTELLIGENCE PLATFORM
        </div>
    </div>
</div>
""", unsafe_allow_html=True)


# ==========================================
# NAVIGATION
# ==========================================

pages = [
    "Overview",
    "Pencarian Berita",
    "Perbandingan Metode",
    "Dataset"
]

if "current_page" not in st.session_state:
    st.session_state.current_page = "Overview"

nav_columns = st.columns(4)

for i, page in enumerate(pages):
    with nav_columns[i]:
        if st.button(
            page,
            key=f"nav_{i}",
            use_container_width=True,
            type=(
                "primary"
                if st.session_state.current_page == page
                else "secondary"
            )
        ):
            st.session_state.current_page = page
            st.rerun()


# ==========================================
# OVERVIEW PAGE
# ==========================================

if st.session_state.current_page == "Overview":

    st.markdown("""
    <div class="hero">
        <h1>Explore Sports News with Intelligence.</h1>
        <p>
            Platform pencarian dan analisis berita olahraga
            menggunakan pendekatan Information Retrieval.
        </p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3, col4 = st.columns(4)

    metrics = [
        ("TOTAL DOKUMEN", f"{len(dataset_df):,}", "📰"),
        ("METODE PENCARIAN", "4", "🔍"),
        ("DATA EVALUASI", f"{len(evaluation_df):,}", "📊"),
        ("ISTILAH INDEX", f"{len(engine.inverted_index):,}", "📚")
    ]

    for col, (label, value, icon) in zip(
        [col1, col2, col3, col4], metrics
    ):
        with col:
            st.markdown(f"""
            <div class="metric-card">
                <div style="font-size:22px;">{icon}</div>
                <div class="metric-label">{label}</div>
                <div class="metric-value">{value}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-title">Performance Overview</div>',
        unsafe_allow_html=True
    )

    fig = px.bar(
        comparison_df,
        x="Metode",
        y="Precision@5",
        text="Precision@5",
        color="Metode",
        title="Precision@5 Comparison"
    )

    fig.update_traces(
        texttemplate="%{text:.2f}",
        textposition="outside"
    )

    fig.update_layout(
        showlegend=False,
        plot_bgcolor="white",
        paper_bgcolor="white",
        font_color="#172554",
        yaxis_range=[0, 1],
        margin=dict(t=60, b=30)
    )

    fig = apply_chart_theme(fig)
    st.plotly_chart(fig, use_container_width=True)

    st.markdown("""
    <div class="section-title">About SPORTIR</div>
    <div style="
        background:white;
        padding:25px;
        border-radius:14px;
        border:1px solid #E5EAF2;
        color:#475569;
        line-height:1.8;
    ">
        SPORTIR merupakan platform pencarian berita olahraga
        yang menerapkan empat pendekatan Information Retrieval,
        yaitu TF-IDF, BM25, Semantic Search, dan Hybrid Search
        menggunakan Reciprocal Rank Fusion (RRF).
        Platform ini dirancang untuk membantu pengguna menemukan
        informasi berita olahraga secara lebih relevan.
    </div>
    """, unsafe_allow_html=True)


# ==========================================
# OTHER PAGES - TEMPORARY PLACEHOLDER
# ==========================================

elif st.session_state.current_page == "Pencarian Berita":

    st.title("🔎 Pencarian Berita")
    st.caption(
        "Temukan berita olahraga menggunakan empat metode Information Retrieval."
    )

    search_col, method_col, limit_col = st.columns([3, 2, 1])

    with search_col:
        query = st.text_input(
            "Masukkan kata kunci",
            placeholder="Contoh: hasil pertandingan sepak bola"
        )

    with method_col:
        method = st.selectbox(
            "Metode pencarian",
            [
                "TF-IDF",
                "BM25",
                "Semantic Search",
                "Hybrid Search RRF"
            ]
        )

    with limit_col:
        top_k = st.selectbox(
            "Jumlah hasil",
            [5, 10, 15, 20]
        )

    if st.button("Cari Berita", type="primary", use_container_width=True):

        if not query.strip():
            st.warning("Masukkan kata kunci terlebih dahulu.")

        else:
            with st.spinner("Sedang mencari berita yang relevan..."):

                if method == "TF-IDF":
                    results = engine.tfidf_retrieval(query, top_k)

                elif method == "BM25":
                    results = engine.bm25_retrieval(query, top_k)

                elif method == "Semantic Search":
                    results = engine.semantic_retrieval(query, top_k)

                else:
                    results = engine.hybrid_retrieval(query, top_k)

            st.session_state.search_results = results
            st.session_state.search_query = query
            st.session_state.search_method = method

    if "search_results" in st.session_state:

        results = st.session_state.search_results

        st.markdown("---")

        st.subheader("Hasil Pencarian")

        st.caption(
            f"Query: {st.session_state.search_query} | "
            f"Metode: {st.session_state.search_method} | "
            f"Ditemukan: {len(results)} berita"
        )

        score_columns = {
            "TF-IDF": "similarity",
            "BM25": "bm25_score",
            "Semantic Search": "semantic_score",
            "Hybrid Search RRF": "rrf_score"
        }

        score_column = score_columns[
            st.session_state.search_method
        ]

        if results.empty:
            st.warning("Tidak ditemukan berita yang relevan.")
        else:
            for index, row in results.iterrows():

                score = row[score_column]

                with st.container(border=True):

                    st.caption(f"RESULT #{index + 1}")

                    st.markdown(f"### {row['title']}")

                    st.caption(
                        f"Document ID: {row['doc_id']}"
                    )

                    st.markdown(
                        f"**Skor relevansi: {float(score):.4f}**"
                    )

                    if "url" in row and pd.notna(row["url"]):
                        st.link_button(
                            "Baca berita asli ↗",
                            str(row["url"])
                        )

elif st.session_state.current_page == "Perbandingan Metode":

    st.title("📊 Perbandingan Metode")
    st.caption(
        "Analisis performa empat metode Information Retrieval "
        "berdasarkan hasil evaluasi dataset."
    )

    metric_options = [
        "Precision@5",
        "Recall@5",
        "F1-Score@5",
        "MAP@5",
        "MRR@5"
    ]

    selected_metric = st.selectbox(
        "Pilih metrik evaluasi",
        metric_options
    )

    # Grafik metrik terpilih
    fig = px.bar(
        comparison_df.sort_values(
            selected_metric,
            ascending=False
        ),
        x="Metode",
        y=selected_metric,
        text=selected_metric,
        color="Metode",
        title=f"Perbandingan {selected_metric}"
    )

    fig.update_traces(
        texttemplate="%{text:.4f}",
        textposition="outside"
    )

    fig.update_layout(
        showlegend=False,
        plot_bgcolor="white",
        paper_bgcolor="white",
        font_color="#172554",
        yaxis_range=[0, 1],
        margin=dict(t=60, b=30)
    )

    fig = apply_chart_theme(fig)
    st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")
    st.subheader("Ringkasan Seluruh Metrik")

    metric_cols = st.columns(5)

    for col, metric in zip(metric_cols, metric_options):

        best_row = comparison_df.loc[
            comparison_df[metric].idxmax()
        ]

        with col:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">{metric}</div>
                <div class="metric-value">
                    {best_row[metric]:.4f}
                </div>
                <div style="
                    font-size:11px;
                    color:#64748B;
                    margin-top:6px;
                ">
                    {best_row['Metode']}
                </div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("---")
    st.subheader("Tabel Perbandingan Metode")

    display_comparison = comparison_df.copy()

    numeric_columns = [
        "Precision@5",
        "Recall@5",
        "F1-Score@5",
        "MAP@5",
        "MRR@5"
    ]

    st.dataframe(
        display_comparison.style.format({
            column: "{:.4f}"
            for column in numeric_columns
        }),
        use_container_width=True,
        hide_index=True
    )

    st.markdown("---")
    st.subheader("Kesimpulan Evaluasi")

    best_precision = comparison_df.loc[
        comparison_df["Precision@5"].idxmax()
    ]

    best_map = comparison_df.loc[
        comparison_df["MAP@5"].idxmax()
    ]

    st.markdown(f"""
    <div style="
        background:white;
        border:1px solid #E5EAF2;
        border-radius:14px;
        padding:24px;
        line-height:1.8;
        color:#475569;
    ">
        <b style="color:#172554;">Hasil evaluasi menunjukkan:</b>
        <ul>
            <li>
                <b>{best_precision['Metode']}</b> memperoleh
                Precision@5 tertinggi sebesar
                {best_precision['Precision@5']:.4f}.
            </li>
            <li>
                <b>{best_map['Metode']}</b> memperoleh
                MAP@5 tertinggi sebesar
                {best_map['MAP@5']:.4f}.
            </li>
            <li>
                Hybrid Search RRF menggabungkan hasil peringkat
                TF-IDF, BM25, dan Semantic Search menggunakan
                Reciprocal Rank Fusion.
            </li>
        </ul>
        Evaluasi dilakukan terhadap 10 query menggunakan
        lima metrik evaluasi retrieval.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    st.subheader("Detail Hasil Evaluasi")

    st.dataframe(
        evaluation_df,
        use_container_width=True,
        hide_index=True
    )

elif st.session_state.current_page == "Dataset":

    st.title("📰 Dataset Berita Olahraga")
    st.caption(
        "Informasi dan eksplorasi dataset yang digunakan oleh SPORTIR."
    )

    # Ringkasan dataset
    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">TOTAL DOKUMEN</div>
            <div class="metric-value">{len(dataset_df):,}</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">TOTAL KOLOM</div>
            <div class="metric-value">{len(dataset_df.columns)}</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">ISTILAH INDEX</div>
            <div class="metric-value">{len(engine.inverted_index):,}</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    # Struktur dataset
    st.subheader("Struktur Dataset")

    structure = pd.DataFrame({
        "Nama Kolom": dataset_df.columns,
        "Tipe Data": [
            str(dataset_df[column].dtype)
            for column in dataset_df.columns
        ],
        "Jumlah Data Terisi": [
            int(dataset_df[column].notna().sum())
            for column in dataset_df.columns
        ],
        "Jumlah Data Kosong": [
            int(dataset_df[column].isna().sum())
            for column in dataset_df.columns
        ]
    })

    st.dataframe(
        structure,
        use_container_width=True,
        hide_index=True
    )

    st.markdown("---")

    # Preview dataset
    st.subheader("Preview Dataset")

    preview_columns = [
        column for column in
        ["doc_id", "title", "url", "content"]
        if column in dataset_df.columns
    ]

    st.dataframe(
        dataset_df[preview_columns].head(20),
        use_container_width=True,
        hide_index=True
    )

    st.caption("Menampilkan maksimal 20 dokumen pertama.")

    st.markdown("---")

    # Distribusi panjang dokumen
    st.subheader("Distribusi Panjang Dokumen")

    if "processed_text" in dataset_df.columns:

        length_df = pd.DataFrame({
            "doc_id": dataset_df["doc_id"],
            "Jumlah Kata": dataset_df["processed_text"]
                .fillna("")
                .apply(lambda value: len(value.split()))
        })

        fig = px.histogram(
            length_df,
            x="Jumlah Kata",
            nbins=25,
            title="Distribusi Jumlah Kata pada Dokumen"
        )

        fig.update_layout(
            plot_bgcolor="white",
            paper_bgcolor="white",
            font_color="#172554"
        )

        fig = apply_chart_theme(fig)
        st.plotly_chart(fig, use_container_width=True)

        st.markdown(
            f"Rata-rata panjang dokumen: "
            f"**{length_df['Jumlah Kata'].mean():.2f} kata**"
        )

    # Download dataset
    st.markdown("---")
    st.subheader("Unduh Dataset")

    csv_data = dataset_df.drop(
        columns=["tokens"],
        errors="ignore"
    ).to_csv(index=False).encode("utf-8")

    st.download_button(
        label="⬇️ Download Dataset CSV",
        data=csv_data,
        file_name="SPORTIR_dataset.csv",
        mime="text/csv",
        use_container_width=True
    )


# ==========================================
# FOOTER
# ==========================================

st.markdown("""
<hr style="border:0.5px solid #E2E8F0;margin-top:50px;">

<div style="
    text-align:center;
    color:#94A3B8;
    font-size:12px;
    padding:10px;
">
    SPORTIR — Sport News Intelligence Platform<br>
    Information Retrieval Project
</div>
""", unsafe_allow_html=True)
