from langchain_groq import ChatGroq

from config.config import (
    GROQ_API_KEY,
    MODEL_NAME,
    TEMPERATURE
)


def get_llm():

    llm = ChatGroq(
        groq_api_key=GROQ_API_KEY,
        model=MODEL_NAME,
        temperature=TEMPERATURE,
    )

    return llm