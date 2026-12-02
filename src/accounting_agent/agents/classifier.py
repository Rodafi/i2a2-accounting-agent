"""Expense classification using an OpenRouter chat model."""

from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

from accounting_agent.config import get_openrouter_api_key

OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1"
MODEL = "openrouter/free"


def classify_expense(description: str) -> str:
    """Classify an expense description and return the model's response."""
    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", "Você é um contador. Classifique a despesa de forma concisa."),
            ("human", "Classifique: {descricao}"),
        ]
    )
    llm = ChatOpenAI(
        model=MODEL,
        api_key=get_openrouter_api_key(),
        base_url=OPENROUTER_BASE_URL,
        max_tokens=300,
    )
    response = (prompt | llm).invoke({"descricao": description})
    if not isinstance(response.content, str):
        raise TypeError("The model returned a non-text response.")
    return response.content
