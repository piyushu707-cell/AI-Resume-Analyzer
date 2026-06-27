"""
Embedding Model
"""

from langchain_huggingface import HuggingFaceEmbeddings

from config.config import EMBEDDING_MODEL


def get_embedding_model():

    embedding = HuggingFaceEmbeddings(

        model_name=EMBEDDING_MODEL,

        model_kwargs={
            "device": "cpu"
        },

        encode_kwargs={
            "normalize_embeddings": True
        }
    )

    return embedding