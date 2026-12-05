from langchain_google_genai import ChatGoogleGenerativeAI
model = "gemini-3.5-flash-lite"
api_key ="AQ.Ab8RN6IO8PqkANvHmAacR8I-juMifMOjdrwP_xsZyIi7XT8qLQ"
temperature = 0.1

llm= ChatGoogleGenerativeAI(
        model=model,
        google_api_key=api_key,
        temperature=temperature,
        max_retries=2,  # helps with occasional free-tier rate limits
    )
response = llm.invoke("""Create a Python application using LangChain and Google Gemini to analyze cultural, business, and harvesting sentiment for Sankranthi 2027 across Andhra Pradesh, Telangana, Tamil Nadu, Kerala, and Karnataka.

Requirements:
1. Identify important business regions in all five states.
2. Identify relevant business and agricultural sentiment websites.
3. Collect and analyze regional information using Gemini.
4. Classify sentiment as Positive, Negative, or Neutral.
5. Consolidate findings from all five states.
6. Generate structured JSON output.

Use Python, LangChain, ChatPromptTemplate, Gemini API, and Pydantic.

Follow secure coding practices, modular code structure, and proper error handling.

Generate complete executable code, requirements.txt, README.md, and a final JSON report.

Do not fabricate data. Ensure correct LangChain API usage.""")
print("Type of response :", type(response).__name__)  # AIMessage
print("Answer           :", response.content)
print("Token usage      :", response.usage_metadata)