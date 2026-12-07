from langchain_google_genai import ChatGoogleGenerativeAI
model = "gemini-3.5-flash-lite"
api_key ="AQ.Ab8RN6KzJbYHKduAi7d1awME2j7rTAa4zxRbLHVRMpZlI8TaJA"
temperature = 0.1

llm= ChatGoogleGenerativeAI(
        model=model,
        google_api_key=api_key,
        temperature=temperature,
        max_retries=2,  # helps with occasional free-tier rate limits
    )

response = llm.invoke("Act as a South Indian Festival Market Research Analyst and Cultural Sentiment Analyst in two sentences.")

print("Type of response :", type(response).__name__)  # AIMessage
print("Answer           :", response.content)
print("Token usage      :", response.usage_metadata)