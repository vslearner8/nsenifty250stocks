import streamlit as st
import pandas as pd
from app.database import DatabaseManager
from app.indicators import IndicatorEngine
from app.charting import ChartBuilder
from app.screener import Screener
from app.ai_explainer import AIExplainer
from app.risk_engine import RiskEngine
from app.portfolio_optimizer import PortfolioOptimizer
from app.trade_journal import TradeJournal
from datetime import datetime
from zoneinfo import ZoneInfo
import os
 
REPORT_FILE = "data/reports/final_screener.xlsx"
 
# ----------------------------------------------------
# PAGE CONFIG
# ----------------------------------------------------
st.set_page_config(page_title="NSE AI Screener",layout="wide")

# ----------------------------------------------------
# SIDEBAR
# ----------------------------------------------------
ist_time = datetime.now(
    ZoneInfo("Asia/Kolkata")
)
 
st.sidebar.success(
    f"Last Refresh: "
    f"{ist_time:%d-%b-%Y %H:%M} IST" )
 
if st.sidebar.button("Refresh Market Data"):
    with st.sidebar.spinner("Updating market data..."):
         os.system( "python -m scripts.daily_update" )
         st.sidebar.success( f"Market Data Updated" )


st.title("NSE AI Screener")

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "📊 Screener",
    "📈 Stock Analysis",
    "🤖 AI Analysis",
    "💼 Portfolio",
    "📒 Trade Journal"
])
 
# ----------------------------------------------------
# LOAD SCREENER REPORT
# ----------------------------------------------------
try:
    final_df = pd.read_excel(REPORT_FILE)
except Exception:
    st.error("Run daily_update.py / main.py first.")
    st.stop()
 
# ----------------------------------------------------
# TOP SCREENER TABLE/SCREENER TAB1
# ----------------------------------------------------
with tab1:
    st.subheader("Latest Screener Results") 

    display_df=final_df.copy()
    display_df.insert(
        0,
        "Rank",
        range(1,len(display_df)+1)
    )
    st.dataframe(
        display_df,
        width='stretch',
        hide_index=True
        )
    
    # ----------------------------------------------------
    # STRONG BUY
    # ----------------------------------------------------
    strong_buy_df = final_df[final_df["Signal"] == "STRONG BUY"]

    strong_buy_display_df = strong_buy_df.copy()

    strong_buy_display_df.insert(
        0,
        'S.No',
        range(1, len(strong_buy_display_df) + 1)
    )
    
    if not strong_buy_display_df.empty:
        st.subheader("STRONG BUY Candidates")
        st.dataframe(
            strong_buy_display_df,
            width='stretch',
            hide_index = True
            )
    
    # ----------------------------------------------------
    # BUY
    # ----------------------------------------------------
    buy_df = final_df[final_df["Signal"] == "BUY"]

    buy_display_df = buy_df.copy()
    buy_display_df.insert(
        0,
        "S.No",
        range(1,len(buy_display_df)+1)
    )
    
    if not buy_display_df.empty:
        st.subheader("BUY Candidates")

        st.dataframe(buy_display_df,
        width='stretch',
        hide_index = True
        )
    
# ----------------------------------------------------
# DOWNLOAD EXCEL REPORT FOR LATEST SCREEN RESULTS
# ----------------------------------------------------
    with open(REPORT_FILE, "rb") as f:
        st.download_button(
            label="Download Excel Report",
            data=f,
            file_name="final_screener.xlsx"
        )
 
# ----------------------------------------------------
# STOCK SELECTOR/STOCK ANALYSIS TAB2
# ----------------------------------------------------
with tab2:
    st.subheader("Stock Analysis")
    
    symbol = st.selectbox(
        "Select Stock",
        sorted(final_df["Symbol"].unique()),
        key="selected_stock"
    )
        
    # ----------------------------------------------------
    # HISTORY DATA
    # ----------------------------------------------------
    stock_df = DatabaseManager.load_symbol_history(symbol)
    
    stock_df.columns = [
        c.upper()
        for c in stock_df.columns
    ]
    
    stock_df = IndicatorEngine.calculate(stock_df)
    
    stock_df = Screener.apply(stock_df)
    
    latest = stock_df.iloc[-1]
    
    # ----------------------------------------------------
    # SCREENER ROW
    # ----------------------------------------------------
    screener_row = final_df[final_df["Symbol"] == symbol].iloc[0]
    
    # ----------------------------------------------------
    # CHART
    # ----------------------------------------------------
    fig = ChartBuilder.build_chart(
        stock_df,
        symbol
    )
    
    st.plotly_chart(
        fig,
        width='stretch'
    )
    
    # ----------------------------------------------------
    # METRICS
    # ----------------------------------------------------
    st.subheader("Key Metrics")
    
    col1, col2, col3, col4, col5 = st.columns(5)
    
    with col1:
        st.metric(
            "Signal",
            latest["Signal"]
        )
    
    with col2:
        st.metric(
            "Close",
            round(latest["CLOSE"], 2)
        )
    
    with col3:
        st.metric(
            "RVOL",
            round(latest["RVOL"], 2)
        )
    
    with col4:
        st.metric(
            "DMA50",
            round(latest["DMA50"], 2)
        )
    
    with col5:
        st.metric(
            "DMA200",
            round(latest["DMA200"], 2)
        )
    
# ----------------------------------------------------
# Risk Analysis
# ----------------------------------------------------
    st.subheader("Risk Analysis")
    
    risk = RiskEngine.calculate(latest)
    
    c1,c2,c3,c4 = st.columns(4)
    
    c1.metric("Entry", round(risk["Entry"],2))
    c2.metric("Stop Loss", round(risk["StopLoss"],2))
    c3.metric("Target", round(risk["Target"],2))
    c4.metric("RR Ratio", round(risk["RR"],2))
    
# ----------------------------------------------------
# MOMENTUM SECTION/AI ANALYSIS TAB3
# ----------------------------------------------------
with tab3:
    symbol=st.session_state.get("selected_stock",
    None
    )

    if symbol:
        st.subheader(f"Stock Name: {symbol}")

    st.subheader("Momentum Analysis")
    
    m1, m2 = st.columns(2)
    
    with m1:
        st.metric(
            "Momentum Score",
            int(screener_row["MomentumScore"])
        )
    
    with m2:
        st.metric(
            "Momentum Signal",
            str(
                screener_row["MomentumSignal"]
            )
        )
    
    # ----------------------------------------------------
    # AI ANALYSIS
    # ----------------------------------------------------
    st.subheader("AI Analysis")
    
    signal = latest["Signal"]
    
    if signal == "STRONG BUY":
        st.success("Why STRONG BUY?")
    elif signal == "BUY":
        st.info("Why BUY?")
    elif signal == "HOLD":
        st.warning("Why HOLD?")
    else:
        st.error("Why AVOID?")
    
    positives, negatives = ( AIExplainer.explain(latest) )
    
    for p in positives:
        st.success(p)
    
    for n in negatives:
        st.error(n)
    
    st.subheader("AI Generated Summary")
 
    summary = AIExplainer.generate_summary(latest)
    
    st.info(summary)
    

 
#st.rerun()


# ----------------------------------------------------
# AI Portfolio Optimizer/PORTFOLIO TAB4
# ----------------------------------------------------
with tab4:
    st.subheader("AI Portfolio Optimizer")
    
    capital = st.number_input(
        "Investment Amount (₹)",
        min_value=10000,
        value=100000,
        step=10000
    )
    
    portfolio_df = PortfolioOptimizer.optimize(
        final_df,
        capital=capital,
        top_n=5
    )
    
    portfolio_display_df = portfolio_df.copy()

    portfolio_display_df.insert(
        0,
        "S.No",
        range(1,len(portfolio_display_df) + 1)
    )
    st.dataframe(
        portfolio_display_df,
        width='stretch',
        hide_index = True
    )
    
    st.write("Suggested allocation across top 5 stocks.")

# ----------------------------------------------------
# Trade Journal/TRADE JOURNALTAB5
# ----------------------------------------------------
with tab5:
    symbol=st.session_state.get("selected_stock",
    None
    )

    if symbol:
        st.subheader(f"Stock Name: {symbol}")
    


    st.subheader("Trade Journal")
    
    with st.expander("Add Trade"):
    
        action = st.selectbox(
            "Action",
            ["BUY", "SELL"]
        )
    
        price = st.number_input(
            "Price",
            min_value=0.0,
            value=float(latest["CLOSE"])
        )
    
        qty = st.number_input(
            "Quantity",
            min_value=1,
            value=1
        )
    
        notes = st.text_area(
            "Notes"
        )
    
        if st.button("Save Trade"):
    
            TradeJournal.save_trade(
                symbol,
                action,
                price,
                qty,
                notes
            )
    
            st.success(
                "Trade saved."
            )
    st.subheader("Trade History")
    
    trades_df = TradeJournal.load_trades()

    trades_display_df = trades_df.copy()

    trades_display_df.insert(
        0,
        "S.No",
        range(1,len(trades_display_df) + 1)
    )
    
    st.dataframe(
        trades_display_df,
        width='stretch',
        hide_index = True
    )
    TRADERS_FILE = "data/trades.csv"
    # ----------------------------------------------------
    # DOWNLOAD EXCEL REPORT FOR TRADE JOURNAL
    # ----------------------------------------------------
    with open(TRADERS_FILE, "rb") as f:
        st.download_button(
        label="Download csv Report",
        data=f,
        file_name="trades.csv"
        )



