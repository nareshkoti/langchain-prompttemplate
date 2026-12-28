from os import getenv

from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq


def main():
    load_dotenv()

    prompt_template = ChatPromptTemplate.from_messages(
        [
            ("system", "You are a {role}."),
            ("user", "Explain me {topic} in simple terms."),
        ]
    )

    llm = ChatGroq(
        model=getenv("MODEL_NAME"),
        api_key=getenv("GROQ_API_KEY"),
    )

    chain = prompt_template | llm | StrOutputParser()

    inputs = {
        "topic": input("Enter a topic to explain: "),
        "role": input("Enter a role to assume: "),
    }

    for chunk in chain.stream(inputs):
        print(chunk, end="", flush=True)
    print()  # Adds a clean newline after streaming finishes


if __name__ == "__main__":
    main()
