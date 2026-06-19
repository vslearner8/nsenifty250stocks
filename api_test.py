import os
from openai import AzureOpenAI
 
# Replace with your actual configuration variables to test
client = AzureOpenAI(
    azure_endpoint="https://hexavarsity-secureapi.azurewebsites.net/api/azureai",
    api_key="c5529ed17912d58a",  
    api_version="2024-12-01-preview"
)
 
try:
    response = client.chat.completions.create(
        model="gpt-5-mini",
        messages=[{"role": "user", "content": "Ping"}]
    )
    print("Success:", response.choices[0].message.content)
except Exception as e:
    print("Authentication/Connection failed:", e)