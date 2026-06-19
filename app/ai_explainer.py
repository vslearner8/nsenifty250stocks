import os
from dotenv import load_dotenv
from openai import AzureOpenAI
 
load_dotenv()
 
AZURE_API_KEY = os.getenv("AZURE_API_KEY")
AZURE_ENDPOINT = os.getenv("AZURE_ENDPOINT")
AZURE_API_VERSION = os.getenv("AZURE_API_VERSION")
AZURE_CHAT_MODEL = os.getenv("MODEL_NAME")
 
client = AzureOpenAI(
    azure_endpoint=AZURE_ENDPOINT,
    api_key=AZURE_API_KEY,
    api_version=AZURE_API_VERSION
)
 
 
class AIExplainer:
 
    @staticmethod
    def explain(row):
 
        positives = []
        negatives = []
 
        if row["CLOSE"] > row["DMA50"]:
            positives.append("Price is above DMA50")
        else:
            negatives.append("Price is below DMA50")
 
        if row["CLOSE"] > row["DMA100"]:
            positives.append("Price is above DMA100")
        else:
            negatives.append("Price is below DMA100")
 
        if row["CLOSE"] > row["DMA200"]:
            positives.append("Price is above DMA200")
        else:
            negatives.append("Price is below DMA200")
 
        if row["RVOL"] > 1.5:
            positives.append("Volume is above average")
        else:
            negatives.append("Volume is below average")
 
        if row["DISTANCE200DMA"] < 10:
            positives.append(
                "Price is not overextended from DMA200"
            )
        else:
            negatives.append(
                "Price is far from DMA200"
            )
 
        return positives, negatives
 
    @staticmethod
    def generate_summary(row):
 
        prompt = f"""
        Analyze this NSE stock:
 
        Close Price: {row['CLOSE']}
        DMA50: {row['DMA50']}
        DMA100: {row['DMA100']}
        DMA200: {row['DMA200']}
        RVOL: {row['RVOL']}
        Signal: {row['Signal']}
 
        Provide:
        1. Trend analysis
        2. Volume analysis
        3. Risk factors
        4. Investment view
 
        Limit response to 100 words.
        """
 
        try:
 
            response = client.chat.completions.create(
                model=AZURE_CHAT_MODEL,
                messages=[
                    {
                        "role": "system",
                        "content":
                        "You are an NSE equity research analyst."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.3,
                max_tokens=200
            )
 
            return response.choices[0].message.content
 
        except Exception as e:
            return f"AI Summary unavailable: {e}"
 