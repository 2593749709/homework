import streamlit as st
import yfinance as yf
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
import altair as alt
from datetime import datetime, timedelta
import time
import os

# =============================================
# Page Configuration
# =============================================
st.set_page_config(
    page_title="Stock Analysis Dashboard",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =============================================
# Custom CSS for Better Styling
# =============================================
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: 700;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 1rem;
    }
    .metric-card {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        border-radius: 10px;
        padding: 15px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    .info-box {
        background: #f8f9fa;
        border-left: 4px solid #667eea;
        padding: 15px;
        border-radius: 5px;
        margin: 10px 0;
    }
    .stButton > button {
        width: 100%;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        font-weight: 600;
        border: none;
        padding: 10px;
        border-radius: 5px;
    }
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 8px rgba(0, 0, 0, 0.2);
    }
</style>
""", unsafe_allow_html=True)

# =============================================
# Title and Description
# =============================================
st.markdown('<h1 class="main-header">📈 Stock Analysis Dashboard</h1>', unsafe_allow_html=True)

col1, col2, col3 = st.columns([2, 1, 1])
with col1:
    st.markdown("""
    This interactive dashboard helps investors analyze stock performance, 
    risk metrics, and technical indicators. Select your data source and stock symbol 
    to generate real-time interactive visualizations.
    """)
with col2:
    st.metric("📊 Market Status", "Open", delta="+0.5%")
with col3:
    st.metric("🕐 Last Updated", datetime.now().strftime("%H:%M"), delta="Just now")

st.divider()

# =============================================
# Helper Functions
# =============================================
def calculate_rsi(prices, period=14):
    """Calculate RSI technical indicator"""
    delta = prices.diff()
    gain = (delta.where(delta > 0, 0)).rolling(window=period).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=period).mean()
    rs = gain / loss
    rsi = 100 - (100 / (1 + rs))
    return rsi

# =============================================
# Sidebar - User Controls
# =============================================
with st.sidebar:
    st.markdown("## ⚙️ Control Panel")
    st.divider()
    
    # Data Source Selection
    st.markdown("### 🔌 Data Source")
    data_source = st.radio(
        "Select data source",
        ["📁 Local CSV Files", "🌐 Yahoo Finance Live"],
        help="Local CSV is stable; Live data is up-to-date but may be rate-limited"
    )
    
    st.divider()
    
    # Stock Selection
    st.markdown("### 🎯 Stock Selection")
    
    if data_source == "📁 Local CSV Files":
        data_folder = "data"
        os.makedirs(data_folder, exist_ok=True)
        
        available_csv = [f.replace('.csv', '') for f in os.listdir(data_folder) if f.endswith('.csv')]
        
        if available_csv:
            stock_display = {
                "MSFT": "Microsoft (MSFT)",
                "AAPL": "Apple (AAPL)",
                "GOOGL": "Google (GOOGL)",
                "AMZN": "Amazon (AMZN)",
                "TSLA": "Tesla (TSLA)",
                "META": "Meta (META)",
                "NVDA": "NVIDIA (NVDA)",
                "JPM": "JPMorgan (JPM)",
                "WMT": "Walmart (WMT)",
                "JNJ": "Johnson & Johnson (JNJ)"
            }
            stock_options = [stock_display.get(s, s) for s in available_csv]
            stock_choice = st.selectbox("Choose stock", stock_options)
            ticker_symbol = available_csv[stock_options.index(stock_choice)]
        else:
            st.warning("⚠️ No CSV files found in data folder")
            ticker_symbol = st.text_input("Enter ticker symbol", value="MSFT").upper()
    else:
        ticker_symbol = st.text_input("Enter ticker symbol", value="MSFT").upper()
        st.caption("Examples: MSFT, AAPL, GOOGL, TSLA, NVDA")
    
    st.divider()
    
    # Time Range Selection
    st.markdown("### 📅 Time Range")
    period_options = {
        "1 Month": "1mo",
        "3 Months": "3mo",
        "6 Months": "6mo",
        "1 Year": "1y",
        "2 Years": "2y",
        "5 Years": "5y"
    }
    period_label = st.select_slider(
        "Select time period",
        options=list(period_options.keys()),
        value="1 Year"
    )
    period = period_options[period_label]
    
    st.divider()
    
    # Technical Indicators
    st.markdown("### 📊 Technical Indicators")
    show_ma20 = st.checkbox("📈 20-day Moving Average", value=True)
    show_ma60 = st.checkbox("📉 60-day Moving Average", value=True)
    show_volume = st.checkbox("📊 Volume Analysis", value=True)
    
    st.divider()
    
    # Refresh Button with Animation
    if st.button("🔄 Refresh Data", use_container_width=True):
        with st.spinner("Refreshing data..."):
            progress_bar = st.progress(0)
            status_text = st.empty()
            for i in range(1, 101):
                status_text.text(f"Loading... {i}%")
                progress_bar.progress(i)
                time.sleep(0.01)
            progress_bar.empty()
            status_text.empty()
            st.cache_data.clear()
            st.rerun()

# =============================================
# Data Loading Functions
# =============================================

@st.cache_data
def load_local_data(ticker):
    """Load data from local CSV file"""
    csv_path = f"data/{ticker}.csv"
    
    if not os.path.exists(csv_path):
        st.error(f"❌ File not found: {csv_path}")
        
        with st.expander("📥 How to get data files"):
            st.markdown("**Option 1: Browser Download**")
            st.markdown(f"1. Visit [Yahoo Finance](https://finance.yahoo.com/quote/{ticker}/history)")
            st.markdown("2. Click **Download** button")
            st.markdown(f"3. Save as `{ticker}.csv` in `data/` folder")
            st.markdown("**Option 2: Terminal Command**")
            st.code(f"curl -L -o data/{ticker}.csv \"https://query1.finance.yahoo.com/v7/finance/download/{ticker}?period1=0&period2=9999999999&interval=1d&events=history\"")
        return None, None
    
    try:
        data = pd.read_csv(csv_path)
        data['Date'] = pd.to_datetime(data['Date'], utc=True)
        data.set_index('Date', inplace=True)
        data.sort_index(inplace=True)
        
        info = {
            'longName': ticker,
            'marketCap': None,
            'trailingPE': None,
            'fiftyTwoWeekHigh': data['High'].max() if not data.empty else 0
        }
        
        return data, info
    except Exception as e:
        st.error(f"❌ Error reading file: {e}")
        return None, None


@st.cache_data(ttl=3600)
def load_online_data(ticker, period_str):
    """Load data from Yahoo Finance Live"""
    
    period_map = {
        "1mo": "1mo", "3mo": "3mo", "6mo": "6mo",
        "1y": "1y", "2y": "2y", "5y": "5y"
    }
    yf_period = period_map.get(period_str, "1y")
    
    max_retries = 2
    for attempt in range(max_retries):
        try:
            with st.spinner(f"🌐 Connecting to Yahoo Finance... (Attempt {attempt+1}/{max_retries})"):
                stock = yf.Ticker(ticker)
                data = stock.history(period=yf_period, timeout=60)
                
                if data.empty:
                    st.warning("⚠️ No data returned. Check ticker symbol.")
                    return None, None
                
                info = stock.info
                st.success(f"✅ Successfully loaded {ticker} data")
                return data, info
                
        except Exception as e:
            if attempt < max_retries - 1:
                time.sleep(3)
            else:
                st.error(f"❌ Failed to load data: {e}")
                return None, None
    
    return None, None

# =============================================
# Load Data
# =============================================
if data_source == "📁 Local CSV Files":
    data, info = load_local_data(ticker_symbol)
else:
    data, info = load_online_data(ticker_symbol, period)

if data is None or data.empty:
    st.error("🚫 Unable to load data. Please check your settings and try again.")
    
    if data_source == "🌐 Yahoo Finance Live":
        st.info("💡 Tip: Switch to 'Local CSV Files' for more stable performance.")
    
    st.stop()

# =============================================
# Filter Data by Time Range (Local Mode)
# =============================================
if data_source == "📁 Local CSV Files":
    period_days = {
        "1 Month": 30, "3 Months": 90, "6 Months": 180,
        "1 Year": 365, "2 Years": 730, "5 Years": 1825
    }
    days = period_days.get(period_label, 365)
    data = data.tail(days)

# =============================================
# Calculate Technical Indicators
# =============================================
data['MA20'] = data['Close'].rolling(window=20).mean()
data['MA60'] = data['Close'].rolling(window=60).mean()
data['Daily_Return'] = data['Close'].pct_change() * 100
data['Volatility'] = data['Daily_Return'].rolling(window=20).std()
data['RSI'] = calculate_rsi(data['Close'])

# Calculate additional metrics
if len(data) > 0:
    total_return = (data['Close'].iloc[-1] / data['Close'].iloc[0] - 1) * 100
    avg_return = data['Daily_Return'].mean()
    std_return = data['Daily_Return'].std()
    sharpe_ratio = (avg_return / std_return * np.sqrt(252)) if std_return > 0 else 0
    max_drawdown = ((data['Close'].cummax() - data['Close']) / data['Close'].cummax() * 100).max()

# =============================================
# Header Section with Key Metrics
# =============================================
stock_names = {
    "MSFT": "Microsoft Corporation", "AAPL": "Apple Inc.",
    "GOOGL": "Alphabet Inc.", "AMZN": "Amazon.com, Inc.",
    "TSLA": "Tesla, Inc.", "META": "Meta Platforms, Inc.",
    "NVDA": "NVIDIA Corporation", "JPM": "JPMorgan Chase & Co.",
    "WMT": "Walmart Inc.", "JNJ": "Johnson & Johnson"
}
display_name = info.get('longName', ticker_symbol) if info else stock_names.get(ticker_symbol, ticker_symbol)

st.markdown(f"## {display_name} ({ticker_symbol})")
st.caption(f"Data Source: {data_source} | Period: {period_label} | Trading Days: {len(data)}")

# Key Metrics in Cards
col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.metric(
        "💰 Current Price",
        f"${data['Close'].iloc[-1]:.2f}",
        delta=f"{data['Close'].iloc[-1] - data['Close'].iloc[-2]:.2f}" if len(data) > 1 else None
    )

with col2:
    st.metric(
        "📈 Total Return",
        f"{total_return:.2f}%",
        delta=f"{total_return:.2f}%"
    )

with col3:
    if info and info.get('marketCap'):
        market_cap = info['marketCap']
        if market_cap > 1e12:
            cap_str = f"${market_cap/1e12:.2f}T"
        elif market_cap > 1e9:
            cap_str = f"${market_cap/1e9:.2f}B"
        else:
            cap_str = f"${market_cap/1e6:.2f}M"
        st.metric("🏢 Market Cap", cap_str)
    else:
        st.metric("📊 Max Price", f"${data['High'].max():.2f}")

with col4:
    st.metric(
        "📉 Volatility",
        f"{std_return:.2f}%",
        delta=None
    )

with col5:
    st.metric(
        "⭐ Sharpe Ratio",
        f"{sharpe_ratio:.2f}",
        delta=None
    )

st.divider()

# =============================================
# Main Chart - Price with Moving Averages
# =============================================
st.markdown("### 📈 Price Movement Analysis")

# Create tabs for different chart views
tab1, tab2, tab3 = st.tabs(["📊 Candlestick Chart", "📈 Line Chart", "📉 Area Chart"])

with tab1:
    fig = go.Figure()
    
    fig.add_trace(go.Candlestick(
        x=data.index,
        open=data['Open'],
        high=data['High'],
        low=data['Low'],
        close=data['Close'],
        name='Price',
        increasing_line_color='#26a69a',
        decreasing_line_color='#ef5350'
    ))
    
    if show_ma20:
        fig.add_trace(go.Scatter(
            x=data.index, y=data['MA20'],
            name='20-day MA',
            line=dict(color='#FFA726', width=1.5)
        ))
    
    if show_ma60:
        fig.add_trace(go.Scatter(
            x=data.index, y=data['MA60'],
            name='60-day MA',
            line=dict(color='#42A5F5', width=1.5)
        ))
    
    fig.update_layout(
        xaxis_title="Date",
        yaxis_title="Price (USD)",
        hovermode='x unified',
        height=500,
        template='plotly_white'
    )
    
    st.plotly_chart(fig, use_container_width=True)

with tab2:
    fig2 = go.Figure()
    fig2.add_trace(go.Scatter(
        x=data.index, y=data['Close'],
        name='Close Price',
        line=dict(color='#1f77b4', width=2),
        fill='tozeroy',
        fillcolor='rgba(31, 119, 180, 0.1)'
    ))
    
    if show_ma20:
        fig2.add_trace(go.Scatter(
            x=data.index, y=data['MA20'],
            name='20-day MA',
            line=dict(color='#ff7f0e', width=1.5)
        ))
    
    if show_ma60:
        fig2.add_trace(go.Scatter(
            x=data.index, y=data['MA60'],
            name='60-day MA',
            line=dict(color='#2ca02c', width=1.5)
        ))
    
    fig2.update_layout(
        xaxis_title="Date",
        yaxis_title="Price (USD)",
        hovermode='x unified',
        height=500,
        template='plotly_white'
    )
    
    st.plotly_chart(fig2, use_container_width=True)

with tab3:
    # Altair area chart
    chart_data = data.reset_index()
    chart = alt.Chart(chart_data).mark_area(
        opacity=0.5,
        color='#1f77b4'
    ).encode(
        x='Date:T',
        y='Close:Q'
    ).properties(
        height=500
    )
    st.altair_chart(chart, use_container_width=True)

# =============================================
# Volume Analysis (if enabled)
# =============================================
if show_volume:
    st.markdown("### 📊 Volume Analysis")
    
    colors = []
    for i in range(len(data)):
        if data['Close'].iloc[i] < data['Open'].iloc[i]:
            colors.append('#ef5350')
        else:
            colors.append('#26a69a')
    
    fig_vol = go.Figure()
    fig_vol.add_trace(go.Bar(
        x=data.index,
        y=data['Volume'],
        name='Volume',
        marker_color=colors,
        opacity=0.7
    ))
    
    fig_vol.update_layout(
        xaxis_title="Date",
        yaxis_title="Volume",
        height=300,
        template='plotly_white'
    )
    
    st.plotly_chart(fig_vol, use_container_width=True)

# =============================================
# Statistical Analysis
# =============================================
st.markdown("### 📊 Statistical Analysis")

col1, col2 = st.columns(2)

with col1:
    st.markdown("#### 📈 Performance Metrics")
    
    positive_pct = (data['Daily_Return'] > 0).sum() / len(data['Daily_Return'].dropna()) * 100
    
    metrics_df = pd.DataFrame({
        'Metric': [
            'Total Return', 'Average Daily Return', 'Daily Return Std Dev',
            'Annualized Sharpe Ratio', 'Maximum Drawdown', 'Positive Days %'
        ],
        'Value': [
            f"{total_return:.2f}%",
            f"{avg_return:.3f}%",
            f"{std_return:.3f}%",
            f"{sharpe_ratio:.2f}",
            f"{max_drawdown:.2f}%",
            f"{positive_pct:.1f}%"
        ]
    })
    
    st.dataframe(
        metrics_df,
        hide_index=True,
        use_container_width=True,
        column_config={
            "Metric": st.column_config.TextColumn("Metric", width="medium"),
            "Value": st.column_config.TextColumn("Value", width="small")
        }
    )

with col2:
    st.markdown("#### 📉 Return Distribution")
    
    fig_hist = go.Figure()
    fig_hist.add_trace(go.Histogram(
        x=data['Daily_Return'].dropna(),
        nbinsx=40,
        name='Returns',
        marker_color='#d62728',
        opacity=0.7
    ))
    
    fig_hist.add_vline(x=0, line_dash="dash", line_color="black")
    fig_hist.add_vline(x=avg_return, line_dash="dot", line_color="green")
    
    fig_hist.update_layout(
        xaxis_title="Daily Return (%)",
        yaxis_title="Frequency",
        height=350,
        template='plotly_white',
        showlegend=False
    )
    
    st.plotly_chart(fig_hist, use_container_width=True)

# =============================================
# Price Range Analysis
# =============================================
st.markdown("### 🎯 Price Range Analysis")

col1, col2 = st.columns(2)

with col1:
    st.markdown("#### 📅 Monthly Return Distribution")
    
    data_copy = data.copy()
    data_copy['Month'] = data_copy.index.month
    
    fig_box = px.box(
        data_copy.dropna(), 
        x='Month', 
        y='Daily_Return',
        labels={'Daily_Return': 'Daily Return (%)', 'Month': 'Month'},
        color_discrete_sequence=['#1f77b4']
    )
    fig_box.update_layout(height=350, template='plotly_white')
    st.plotly_chart(fig_box, use_container_width=True)

with col2:
    st.markdown("#### 📋 Price Summary")
    
    summary_df = pd.DataFrame({
        'Statistic': ['Open', 'High', 'Low', 'Close', 'Volume'],
        'Mean': [
            f"${data['Open'].mean():.2f}",
            f"${data['High'].mean():.2f}",
            f"${data['Low'].mean():.2f}",
            f"${data['Close'].mean():.2f}",
            f"{data['Volume'].mean():,.0f}"
        ],
        'Min': [
            f"${data['Open'].min():.2f}",
            f"${data['High'].min():.2f}",
            f"${data['Low'].min():.2f}",
            f"${data['Close'].min():.2f}",
            f"{data['Volume'].min():,.0f}"
        ],
        'Max': [
            f"${data['Open'].max():.2f}",
            f"${data['High'].max():.2f}",
            f"${data['Low'].max():.2f}",
            f"${data['Close'].max():.2f}",
            f"{data['Volume'].max():,.0f}"
        ]
    })
    
    st.dataframe(summary_df, hide_index=True, use_container_width=True)

# =============================================
# Data Explorer (Expandable)
# =============================================
with st.expander("🔍 Explore Raw Data"):
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("#### Recent Trading Data")
        st.dataframe(
            data.tail(20).style.background_gradient(subset=['Close'], cmap='RdYlGn'),
            use_container_width=True
        )
    
    with col2:
        st.markdown("#### Download Data")
        csv = data.to_csv()
        st.download_button(
            label="📥 Download as CSV",
            data=csv,
            file_name=f"{ticker_symbol}_{datetime.now().strftime('%Y%m%d')}.csv",
            mime="text/csv"
        )
        
        st.markdown("#### Quick Stats")
        st.write(f"**Total Records:** {len(data)}")
        st.write(f"**Date Range:** {data.index[0].date()} to {data.index[-1].date()}")
        st.write(f"**Trading Days:** {len(data)}")

# =============================================
# Footer
# =============================================
st.divider()

col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    st.markdown(f"""
    <div style='text-align: center; color: #666;'>
        <p>📊 <strong>Stock Analysis Dashboard</strong> | Data Source: {data_source}</p>
        <p>Last Updated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
        <p style='font-size: 0.9rem;'>⚠️ This tool is for educational purposes only. Not financial advice.</p>
    </div>
    """, unsafe_allow_html=True)