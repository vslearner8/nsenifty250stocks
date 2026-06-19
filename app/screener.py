class Screener:
 
    @staticmethod
    def signal(row):
 
        score = 0
 
        # Trend Strength
 
        if row["CLOSE"] > row["DMA50"]:
            score += 1
 
        if row["CLOSE"] > row["DMA100"]:
            score += 1
 
        if row["CLOSE"] > row["DMA200"]:
            score += 1
 
        # Volume Confirmation
 
        if row["RVOL"] > 1.5:
            score += 1
 
        # Healthy Extension
 
        if row["DISTANCE200DMA"] < 10:
            score += 1
 
        # Final Classification
 
        if score >= 5:
            return "STRONG BUY"
 
        elif score == 4:
            return "BUY"
 
        elif score == 3:
            return "HOLD"
 
        return "AVOID"
 
    @staticmethod
    def apply(df):
 
        if len(df) == 0:
            return df
 
        df["Signal"] = df.apply(
            Screener.signal,
            axis=1
        )
 
        return df