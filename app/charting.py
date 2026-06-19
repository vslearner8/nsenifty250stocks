from plotly.subplots import make_subplots
import plotly.graph_objects as go
 
 
class ChartBuilder:
 
    @staticmethod
    def build_chart(df, symbol):
 
        fig = make_subplots(
            rows=2,
            cols=1,
            shared_xaxes=True,
            vertical_spacing=0.05,
            row_heights=[0.7, 0.3]
        )
 
        # Price
        fig.add_trace(
            go.Scatter(
                x=df["DATE"],
                y=df["CLOSE"],
                name="Close"
            ),
            row=1,
            col=1
        )
 
        fig.add_trace(
            go.Scatter(
                x=df["DATE"],
                y=df["DMA50"],
                name="DMA50"
            ),
            row=1,
            col=1
        )
 
        fig.add_trace(
            go.Scatter(
                x=df["DATE"],
                y=df["DMA100"],
                name="DMA100"
            ),
            row=1,
            col=1
        )
 
        fig.add_trace(
            go.Scatter(
                x=df["DATE"],
                y=df["DMA200"],
                name="DMA200"
            ),
            row=1,
            col=1
        )
 
        # Volume
        fig.add_trace(
            go.Bar(
                x=df["DATE"],
                y=df["VOLUME"],
                name="Volume"
            ),
            row=2,
            col=1
        )
 
        fig.update_layout(
            title=f"{symbol} Trend Analysis",
            height=800
        )

        #---------------------
        # Volume Spike
        #---------------------
        volume_spike = (
            df["RVOL"] > 1.5
            )
            
        
        #------------------
        #Highlight spikes
        #-------------------    
        df["VolumeSpike"] = (
                df["RVOL"] > 1.5
            )
            
 
        return fig

        