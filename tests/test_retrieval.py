from pipeline.retrieval import ResumeRetriever


def main():
    retriever = ResumeRetriever()

    query = "Python Machine Learning SQL"

    docs = retriever.retrieve(query)

    print(f"\nRetrieved {len(docs)} documents\n")

    for i, doc in enumerate(docs, 1):
        print("=" * 70)
        print(f"Result {i}")
        print("=" * 70)
        print("Source:", doc.metadata.get("source", "Unknown"))
        print(doc.page_content[:500])
        print()


if __name__ == "__main__":
    main()