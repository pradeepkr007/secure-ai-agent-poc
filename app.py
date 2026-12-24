from dotenv import load_dotenv
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from agent import build_agent
from encryption import encrypt_document
from key_manager import LocalKeyManager
from document_store import build_document_store

load_dotenv()

def get_authenticated_subject() -> str:
    """Stand-in for a real authentication layer.

    In a real deployment, the identity comes from a validated session or
    token, never from a user-typed string or an LLM-generated argument.
    """
    return input("Sign in as (alice / bob): ")
    #return input("Sign in as (alice / bob): ").strip().lower()

def main():
    key_manager = LocalKeyManager.load_or_create()
    document_store = build_document_store(key_manager)

    subject = get_authenticated_subject()
    agent = build_agent(subject, document_store, key_manager)

    while True:
        question = input("\n Ask a question: ")
        if question.lower() in {"exit", "quit"}:
            break

        result = agent.invoke({
            "messages": [
                {"role": "user", "content": question}
            ]
        })

        print("\n Answer:")
        print(result["messages"][-1].text)

if __name__ == "__main__":
    main()