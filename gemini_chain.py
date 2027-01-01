
import os
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_google_genai.chat_models import GoogleAPIError, ChatGoogleGenerativeAIError

api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    raise ValueError("Set GOOGLE_API_KEY in your environment before running.")

primary_llm = ChatGoogleGenerativeAI(
    model="gemini-3.8-flash",
    temperature=0.7,
    max_retries=3,
    google_api_key=api_key,
)

fallback_llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    temperature=0.7,
    max_retries=2,
    google_api_key=api_key,
)

prompt = PromptTemplate.from_template(
    "when ai was created ?"
)
parser = StrOutputParser()

try:
    result = (prompt | primary_llm | parser).invoke({})
    print("Suggested Skill (primary):\n", result)
except (GoogleAPIError, ChatGoogleGenerativeAIError) as e:
    print("Primary model unavailable, trying fallback...", e)
    result = (prompt | fallback_llm | parser).invoke({})
    print("Suggested Skill (fallback):\n", result)