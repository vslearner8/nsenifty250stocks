import pandas as pd
 
 
class PortfolioOptimizer:
 
    @staticmethod
    def optimize(df, capital=100000, top_n=5):
 
        # Select best stocks
        portfolio = df.head(top_n).copy()
 
        allocation_per_stock = capital / top_n
 
        portfolio["Allocation"] = allocation_per_stock
 
        portfolio["Quantity"] = (
            portfolio["Allocation"] / portfolio["Close"] ).astype(int)
 
        portfolio["InvestedAmount"] = (
            portfolio["Quantity"] * portfolio["Close"] )
 
        return portfolio[
            [
                "Symbol",
                "Signal",
                "Close",
                "MomentumScore",
                "Quantity",
                "InvestedAmount"
            ]
        ]