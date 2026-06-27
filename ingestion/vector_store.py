"""
Chroma Vector Store
"""

from langchain_community.vectorstores import Chroma

from config.config import CHROMA_PATH

from ingestion.embedding import get_embedding_model


class ResumeVectorStore:

    def __init__(self):

        self.embedding = get_embedding_model()

    def create_vector_store(self, chunks):

        vectordb = Chroma.from_documents(

            documents=chunks,

            embedding=self.embedding,

            persist_directory=CHROMA_PATH
        )

        vectordb.persist()

        return vectordb

    def load_vector_store(self):

        vectordb = Chroma(

            persist_directory=CHROMA_PATH,

            embedding_function=self.embedding
        )

        return vectordb