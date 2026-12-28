from os import getenv

from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq
from langchain_pymupdf4llm import PyMuPDF4LLMLoader
from pydantic import SecretStr


def main():
    load_dotenv()

    model_name = getenv("MODEL_NAME")
    if not model_name:
        raise RuntimeError("MODEL_NAME environment variable is not set")

    prompt_template = ChatPromptTemplate.from_messages(
        [
            ("system", "You are a {role}."),
            ("user", "Explain me {topic} in simple terms."),
        ]
    )

    model_name = getenv("MODEL_NAME")
    api_key = getenv("GROQ_API_KEY")

    if not model_name or not api_key:
        raise ValueError("MODEL_NAME and GROQ_API_KEY must be set in .env")

    llm = ChatGroq(
        model=model_name,
        api_key=SecretStr(api_key),
        temperature=0.7,
    )

    chain = prompt_template | llm | StrOutputParser()

    inputs = {
        "topic": input("Enter a topic to explain: "),
        "role": input("Enter a role to assume: "),
    }

    for chunk in chain.stream(inputs):
        print(chunk, end="", flush=True)
    print()  # Adds a clean newline after streaming finishes

    document = PyMuPDF4LLMLoader(file_path="D:\\Agentic_AI\\Court-trail.pdf").load()

    print(document[0].metadata)

    for doc in document:
        print(f"--- Page {doc.metadata['page'] + 1} ---")
        print(doc.page_content)


if __name__ == "__main__":
    main()
