"""
Resume Ingestion Pipeline

Pipeline

Load Documents
↓

Split Documents
↓

Generate Embeddings
↓

Store in ChromaDB
"""

from config.config import RESUME_FOLDER

from ingestion.loader import ResumeLoader
from ingestion.splitter import ResumeSplitter
from ingestion.vector_store import ResumeVectorStore


class ResumeIngestionPipeline:

    def __init__(self):

        self.loader = ResumeLoader(RESUME_FOLDER)

        self.splitter = ResumeSplitter()

        self.vector = ResumeVectorStore()

    def run(self):

        print("=" * 60)
        print("Loading resumes...")
        print("=" * 60)

        docs = self.loader.load_documents()

        print(f"Loaded {len(docs)} documents")

        print("=" * 60)

        chunks = self.splitter.split(docs)

        print(f"Created {len(chunks)} chunks")

        print("=" * 60)

        self.vector.create_vector_store(chunks)

        print("Vector database created successfully!")

        print("=" * 60)


if __name__ == "__main__":
    pipeline = ResumeIngestionPipeline()
    pipeline.run()
    ResumeIngestionPipeline().run()