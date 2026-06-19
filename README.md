Markdown
# NSE AI Screener

Automated NSE stock screener using:
- NSE Bhavcopy
- DMA50/100/200
- Volume Analysis
- Excel Export
- Streamlit Dashboard
- GitHub Actions Automation

streamlit run streamlit_app.py --server.port 8501 --server.address 0.0.0.0
streamlit run streamlit_dashboard.py --server.port 8500 --server.address 0.0.0.0


DMA values are calculated using historical close prices
stored in local database.
 
Values may differ slightly from NSE, TradingView,
Chartink and broker platforms due to:
 
- adjusted close calculations
- dividend adjustments
- corporate actions
- data vendor differences