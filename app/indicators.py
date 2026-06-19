class IndicatorEngine:
 
    @staticmethod
    def calculate(df):
 
        # ---------------------------------
        # Sort by DATE
        # ---------------------------------
 
        df = df.sort_values("DATE").reset_index(drop=True)
 
        # ---------------------------------
        # DMA Calculations
        # ---------------------------------
 
        df["DMA50"] = (
 
            df["CLOSE"].rolling(window=50).mean()
        )
 
        df["DMA100"] = (
 
            df["CLOSE"].rolling(window=100).mean()
        )
 
        df["DMA200"] = (
 
            df["CLOSE"].rolling(window=200).mean()
        )
 
        # ---------------------------------
        # Relative Volume
        # ---------------------------------
 
        df["VOL_AVG20"] = (
 
            df["VOLUME"].rolling(20).mean()
        )
 
        df["RVOL"] = (df["VOLUME"] / df["VOL_AVG20"]
        )
 
        # ---------------------------------
        # Distance from DMA200
        # ---------------------------------
 
        df["DISTANCE200DMA"] = (
 
            (df["CLOSE"] - df["DMA200"]) / df["DMA200"] ) * 100
 
        #---------------------
        # 52 Week High
        #--------------------

        df["HIGH_52W"] = (
            df["CLOSE"].rolling(252).max()
        )

        #--------------------
        # Breakout Detection
        #-------------------

        df["BREAKOUT_52W"] = (
            df["CLOSE"]>=df["HIGH_52W"]*0.98

        )
        return df