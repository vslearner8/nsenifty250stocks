class RiskEngine:
 
    @staticmethod
    def calculate(latest):
 
        entry = latest["CLOSE"]+0.20
 
        stop_loss = latest["DMA50"]
 
        target = entry * 1.15
 
        risk_pct = ( (entry - stop_loss)/entry ) * 100
 
        reward_pct = ((target - entry)/ entry) * 100
 
        rr_ratio = reward_pct / risk_pct
 
        return {
            "Entry": entry,
            "StopLoss": stop_loss,
            "Target": target,
            "RR": rr_ratio
        }