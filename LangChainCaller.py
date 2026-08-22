import logging
from typing import Optional
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI

logging.basicConfig(level=logging.INFO)

CONFIG_PATH = "/Users/ashutoshmishra/PycharmProjects/flaskapp/config.env"
load_dotenv(CONFIG_PATH)

# Initialize model and chain once at startup
llm = ChatGoogleGenerativeAI(model="gemini-3.6-flash")

prompt_template = ChatPromptTemplate.from_messages([
    ("system", "You are a friendly and concise assistant."),
    ("user", "Say hello to {name} in a creative and memorable way!")
])

chain = prompt_template | llm

def _extract_text(response_content) -> str:
    if isinstance(response_content, list):
        return "".join([block["text"] for block in response_content if "text" in block])
    return str(response_content)

def generate_greeting(name: str) -> Optional[str]:
    """Generates a creative greeting for a given name."""
    if not name or not name.strip():
        return None

    try:
        response = chain.invoke({"name": name.strip()})
        return _extract_text(response.content)
    except Exception as e:
        logging.error(f"Error invoking LangChain model: {e}")
        return None