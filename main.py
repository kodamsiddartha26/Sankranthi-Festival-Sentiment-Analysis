import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GOOGLE_API_KEY")

print("API key loaded:", bool(API_KEY))

from langchain_google_genai import ChatGoogleGenerativeAI
model = "gemini-3.5-flash-lite"
api_key ="AQ.Ab8RN6IO8PqkANvHmAacR8I-juMifMOjdrwP_xsZyIi7XT8qLQ"

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    api_key=API_KEY
)
response = llm.invoke("""Develop a Python application using LangChain and Google Gemini to analyze cultural, business, and harvesting sentiment for Sankranthi 2027 across Andhra Pradesh, Telangana, Tamil Nadu, Kerala, and Karnataka.

1. Identify major business regions in all five states.
2. Identify reliable business and agricultural websites.
3. Collect and analyze regional information.
4. Classify sentiment as Positive, Negative, or Neutral.
5. Consolidate findings and generate structured JSON output.

Use ChatPromptTemplate, Gemini API, and Pydantic.

Ensure:
- Complete task implementation.
- Secure API key management.
- Modular and reusable code.
- Proper error handling.
- Correct LangChain API usage.

Generate executable Python code, requirements.txt, and README.md. Do not fabricate data.""")
print("Type of response :", type(response).__name__)  # AIMessage
print("Answer           :", response.content)
print("Token usage      :", response.usage_metadata)