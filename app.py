from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

from retriever import retriever
from prompt import prompt
from llm import llm


def format_docs(documents):
    """
    Convert the retrieved Document objects into
    one formatted string.
    """

    return "\n\n".join(
        doc.page_content
        for doc in documents
    )


rag_chain = (
    {
        "context": retriever | format_docs,
        "question": RunnablePassthrough(),
    }
    | prompt
    | llm
    | StrOutputParser()
)


def main():

    print("=" * 60)
    print("      ChaiCode Documentation RAG Chatbot")
    print("=" * 60)
    print("Type 'exit' to quit.\n")

    while True:

        question = input("You : ")

        if question.lower() == "exit":
            print("\nGoodbye 👋")
            break

        try:

            answer = rag_chain.invoke(question)

            print("\nAssistant :\n")
            print(answer)
            print()

        except Exception as e:

            print("\nError:")
            print(e)


if __name__ == "__main__":
    main()