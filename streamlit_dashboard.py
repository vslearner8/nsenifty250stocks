import streamlit as st
import pandas as pd
 
st.set_page_config(
    page_title="NSE AI Screener",
    layout="wide"
)
 
st.title("📈 NSE AI Momentum Screener")
 
df = pd.read_excel(
    "data/reports/final_screener.xlsx"
)
print(df.columns.tolist())
# Sidebar filters
 
st.sidebar.header("Filters")
 
signal_filter = st.sidebar.multiselect(
    label="Signal",
    options=df["Signal"].unique(),
    default=df["Signal"].unique()
)
 #print(df.columns.tolist())
sector_filter = st.sidebar.multiselect(
    label="Sector",    
    options=sorted(df["Sector"].dropna().unique()),
    default=sorted(df["Sector"].dropna().unique())
)
 
filtered_df = df[
    (df["Signal"].isin(signal_filter))
    &
    (df["Sector"].isin(sector_filter))
]
 
# Metrics
 
col1, col2, col3 = st.columns(3)
 
col1.metric(
    "Stocks",
    len(filtered_df)
)
 
col2.metric(
    "Strong Buy",
    len(
        filtered_df[
            filtered_df["Signal"]
            == "STRONG BUY"
        ]
    )
)
 
col3.metric(
    "Buy",
    len(
        filtered_df[
            filtered_df["Signal"]
            == "BUY"
        ]
    )
)
 
st.dataframe(
    filtered_df,
    use_container_width=True
)
 
with open(
    "data/reports/final_screener.xlsx",
    "rb"
) as file:
 
    st.download_button(
        label="Download Excel",
        data=file,
        file_name="final_screener.xlsx"
    )
 