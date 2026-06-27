from ingestion.vector_store import ResumeVectorStore

from config.config import TOP_K


class ResumeRetriever:

    def __init__(self):

        vector = ResumeVectorStore()

        self.db = vector.load_vector_store()

    def retrieve(self, query):

        docs = self.db.similarity_search(

            query,

            k=TOP_K

        )

        return docs
    