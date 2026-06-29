import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import numpy as np

# === КОНФИГУРАЦИЯ СТРАНИЦЫ ===
st.set_page_config(page_title="Аналитика просчета ячеек", page_icon="📊", layout="wide")

# === ТРЕНДЫ 2026: КАСТОМНЫЙ CSS ===
st.markdown("""
<style>
    /* === ОСНОВА: PREMIUM DARK THEME === */
    .stApp {
        background: linear-gradient(135deg, #0a0a0f 0%, #1a1a2e 50%, #16213e 100%);
        color: #e8e8e8;
    }
    
    /* === УБИРАЕМ СТАНДАРТНЫЕ ОТСТУПЫ STREAMLIT === */
    .block-container {
        padding-top: 2rem !important;
        padding-bottom: 2rem !important;
        max-width: 1400px !important;
    }
    
    /* === ЗАГОЛОВКИ: КРУПНАЯ ТИПОГРАФИКА === */
    h1 {
        font-size: 2.5rem !important;
        font-weight: 700 !important;
        color: #ffffff !important;
        letter-spacing: -0.5px !important;
        margin-bottom: 0.5rem !important;
        text-shadow: 0 2px 10px rgba(102, 126, 234, 0.3);
    }
    
    h2 {
        font-size: 1.5rem !important;
        font-weight: 600 !important;
        color: #ffffff !important;
        margin-top: 2rem !important;
        margin-bottom: 1rem !important;
    }
    
    h3 {
        font-size: 1.2rem !important;
        font-weight: 500 !important;
        color: #b8b8b8 !important;
    }
    
    /* === GLASSMORPHISM КАРТОЧКИ KPI === */
    div[data-testid="stMetric"] {
        background: rgba(255, 255, 255, 0.03);
        backdrop-filter: blur(20px);
        -webkit-backdrop-filter: blur(20px);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 20px;
        padding: 1.5rem;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
        transition: all 0.3s ease;
    }
    
    div[data-testid="stMetric"]:hover {
        border-color: rgba(102, 126, 234, 0.4);
        transform: translateY(-2px);
        box-shadow: 0 12px 40px rgba(102, 126, 234, 0.15);
    }
    
    div[data-testid="stMetric"] label {
        color: #a0a0a0 !important;
        font-size: 0.85rem !important;
        font-weight: 500 !important;
        text-transform: uppercase !important;
        letter-spacing: 1px !important;
    }
    
    div[data-testid="stMetric"] div[data-testid="stMetricValue"] {
        font-size: 2.2rem !important;
        font-weight: 700 !important;
        color: #ffffff !important;
        font-family: 'SF Pro Display', -apple-system, sans-serif !important;
    }
    
    /* === ФИЛЬТРЫ: СОВРЕМЕННЫЙ СТИЛЬ === */
    .stDateInput label, .stMultiSelect label {
        color: #b8b8b8 !important;
        font-size: 0.9rem !important;
        font-weight: 500 !important;
        text-transform: uppercase !important;
        letter-spacing: 0.5px !important;
    }
    
    .stDateInput input, .stMultiSelect div[data-baseweb="select"] {
        background: rgba(255, 255, 255, 0.05) !important;
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
        border-radius: 12px !important;
        color: #ffffff !important;
        padding: 0.5rem !important;
    }
    
    /* === РАЗДЕЛИТЕЛИ === */
    hr {
        border: none !important;
        height: 1px !important;
        background: linear-gradient(90deg, transparent, rgba(102, 126, 234, 0.3), transparent) !important;
        margin: 2rem 0 !important;
    }
    
    /* === ТАБЛИЦА === */
    .stDataFrame {
        border-radius: 16px !important;
        overflow: hidden !important;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3) !important;
    }
    
    /* === EXPANDER === */
    .streamlit-expanderHeader {
        background: rgba(255, 255, 255, 0.03) !important;
        border: 1px solid rgba(255, 255, 255, 0.08) !important;
        border-radius: 12px !important;
        color: #b8b8b8 !important;
        font-weight: 500 !important;
    }
    
    /* === ПОДПИСЬ === */
    .stCaption {
        text-align: center !important;
        color: #666666 !important;
        font-size: 0.85rem !important;
        margin-top: 3rem !important;
        padding-top: 2rem !important;
        border-top: 1px solid rgba(255, 255, 255, 0.05) !important;
    }
    
    /* === СКРОЛЛБАР === */
    ::-webkit-scrollbar {
        width: 8px;
        height: 8px;
    }
    
    ::-webkit-scrollbar-track {
        background: rgba(255, 255, 255, 0.02);
        border-radius: 10px;
    }
    
    ::-webkit-scrollbar-thumb {
        background: rgba(102, 126, 234, 0.3);
        border-radius: 10px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: rgba(102, 126, 234, 0.5);
    }
</style>
""", unsafe_allow_html=True)

# === ЗАГОЛОВОК ===
st.title("Аналитика просчета ячеек")
st.markdown("##### Мониторинг несоответствий и эффективности устранения")

# === ГЕНЕРАЦИЯ ДАННЫХ ===
@st.cache_data
def generate_demo_data():
    np.random.seed(42)
    months = pd.date_range('2025-01-01', '2026-06-01', freq='MS')
    data = []
    for month in months:
        cells_count = np.random.randint(800, 1500)
        discrepancies = np.random.randint(20, 120)
        reasons = {
            'Ошибка в проекте': int(discrepancies * 0.35),
            'Человеческий фактор': int(discrepancies * 0.25),
            'Некорректные замеры': int(discrepancies * 0.20),
            'Изменение ТЗ': int(discrepancies * 0.15),
            'Другое': int(discrepancies * 0.05)
        }
        for reason, count in reasons.items():
            data.append({
                'Месяц': month, 'Объем_просчета': cells_count, 'Несоответствий': discrepancies,
                'Причина': reason, 'Количество': count,
                'Устранено': int(count * np.random.uniform(0.6, 0.95)),
                'В_работе': int(count * np.random.uniform(0.05, 0.35))
            })
    return pd.DataFrame(data)

df = generate_demo_data()

# === ФИЛЬТРЫ ===
col1, col2 = st.columns([2, 1])
with col1:
    date_range = st.date_input(
        "Период анализа",
        value=(df['Месяц'].min(), df['Месяц'].max()),
        min_value=df['Месяц'].min(),
        max_value=df['Месяц'].max()
    )
with col2:
    reason_filter = st.multiselect(
        "Причины несоответствий",
        options=df['Причина'].unique(),
        default=df['Причина'].unique()
    )

if len(date_range) == 2:
    mask = ((df['Месяц'].dt.date >= date_range[0]) & 
            (df['Месяц'].dt.date <= date_range[1]) & 
            (df['Причина'].isin(reason_filter)))
    df_filtered = df[mask]
else:
    df_filtered = df

# === KPI КАРТОЧКИ ===
st.markdown("## Ключевые показатели")
kpi1, kpi2, kpi3, kpi4 = st.columns(4)

total_cells = df_filtered['Объем_просчета'].sum() // len(reason_filter) if len(reason_filter) > 0 else 0
total_discrepancies = df_filtered['Несоответствий'].sum() // len(reason_filter) if len(reason_filter) > 0 else 0
total_eliminated = df_filtered['Устранено'].sum()
total_in_progress = df_filtered['В_работе'].sum()
elimination_rate = (total_eliminated / (total_eliminated + total_in_progress) * 100) if (total_eliminated + total_in_progress) > 0 else 0

with kpi1:
    st.metric("Всего просчитано", f"{total_cells:,}")
with kpi2:
    st.metric("Несоответствий", f"{total_discrepancies:,}")
with kpi3:
    st.metric("Устранено", f"{total_eliminated:,}")
with kpi4:
    st.metric("% устранения", f"{elimination_rate:.1f}%")

st.markdown("---")

# === ГРАФИК: ОБЪЕМ ПРОСЧЕТА ===
st.markdown("## Объем просчета ячеек")
monthly_cells = df_filtered.groupby('Месяц')['Объем_просчета'].first().reset_index()
fig1 = px.bar(
    monthly_cells, 
    x='Месяц', 
    y='Объем_просчета',
    labels={'Объем_просчета': 'Количество ячеек', 'Месяц': ''}
)
fig1.update_traces(marker_color='rgba(102, 126, 234, 0.8)')
fig1.update_layout(
    height=400,
    plot_bgcolor='rgba(0,0,0,0)',
    paper_bgcolor='rgba(0,0,0,0)',
    font=dict(color='#b8b8b8', size=12),
    xaxis=dict(showgrid=False, zeroline=False),
    yaxis=dict(showgrid=True, gridcolor='rgba(255,255,255,0.05)', zeroline=False),
    margin=dict(l=0, r=0, t=20, b=0)
)
st.plotly_chart(fig1, use_container_width=True)

st.markdown("---")

# === ГРАФИК: ДИНАМИКА УСТРАНЕНИЯ ===
st.markdown("## Динамика устранения несоответствий")
dynamics = df_filtered.groupby('Месяц').agg({'Устранено': 'sum', 'В_работе': 'sum'}).reset_index()
fig3 = go.Figure()
fig3.add_trace(go.Scatter(
    x=dynamics['Месяц'], 
    y=dynamics['Устранено'], 
    mode='lines+markers', 
    name='Устранено',
    line=dict(color='#00CC96', width=3),
    marker=dict(size=8)
))
fig3.add_trace(go.Scatter(
    x=dynamics['Месяц'], 
    y=dynamics['В_работе'], 
    mode='lines+markers', 
    name='В работе',
    line=dict(color='#EF553B', width=3),
    marker=dict(size=8)
))
fig3.update_layout(
    height=400,
    plot_bgcolor='rgba(0,0,0,0)',
    paper_bgcolor='rgba(0,0,0,0)',
    font=dict(color='#b8b8b8', size=12),
    xaxis=dict(showgrid=False, zeroline=False),
    yaxis=dict(showgrid=True, gridcolor='rgba(255,255,255,0.05)', zeroline=False),
    legend=dict(bgcolor='rgba(0,0,0,0)', font=dict(color='#b8b8b8')),
    margin=dict(l=0, r=0, t=20, b=0)
)
st.plotly_chart(fig3, use_container_width=True)

st.markdown("---")

# === ДЕТАЛИЗАЦИЯ ===
st.markdown("## Детализация по месяцам")
summary_table = df_filtered.groupby('Месяц').agg({
    'Объем_просчета': 'first',
    'Несоответствий': 'first',
    'Устранено': 'sum',
    'В_работе': 'sum'
}).reset_index()
summary_table['% устранения'] = (summary_table['Устранено'] / (summary_table['Устранено'] + summary_table['В_работе']) * 100).round(1)
st.dataframe(summary_table, use_container_width=True, height=300)

st.markdown("---")

# === ИНСТРУКЦИЯ ===
with st.expander("Как подключить реальные данные из Excel"):
    st.markdown("""
    **Шаг 1:** Подготовьте Excel файл со следующими колонками: `Дата`, `Объем_просчета`, `Несоответствий`, `Причина`, `Статус`.
    
    **Шаг 2:** Замените функцию `generate_demo_data()` на загрузку Excel.
    
    **Шаг 3:** Добавьте `st.file_uploader` для загрузки файла через интерфейс.
    """)

# === ПОДПИСЬ ===
st.markdown("---")
st.caption("Дашборд создал Карандаев Д.Е")