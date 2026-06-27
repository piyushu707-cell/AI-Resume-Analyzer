"""
Document Loader

Supports:
- PDF
- DOCX
- TXT
"""

from pathlib import Path

from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader,
    UnstructuredWordDocumentLoader,
)


class ResumeLoader:
    def __init__(self, folder_path: str):
        self.folder_path = Path(folder_path)

    def load_documents(self):
        """
        Load all supported resume files.

        Returns:
            list[Document]
        """
        documents = []

        if not self.folder_path.exists():
            raise FileNotFoundError(
                f"Resume folder not found: {self.folder_path}"
            )

        for file in self.folder_path.iterdir():
            suffix = file.suffix.lower()

            try:
                if suffix == ".pdf":
                    loader = PyPDFLoader(str(file))
                elif suffix == ".docx":
                    loader = UnstructuredWordDocumentLoader(str(file))
                elif suffix == ".txt":
                    loader = TextLoader(str(file), encoding="utf-8")
                else:
                    continue

                docs = loader.load()

                for doc in docs:
                    doc.metadata["source"] = file.name

                documents.extend(docs)

            except Exception as e:
                print(f"Error loading {file.name}: {e}")

        return documents