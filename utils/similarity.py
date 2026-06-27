from sentence_transformers import SentenceTransformer

from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)


def calculate_similarity(
        resume,
        job_description
):

    embedding1 = model.encode(
        resume
    )

    embedding2 = model.encode(
        job_description
    )

    score = cosine_similarity(
        [embedding1],
        [embedding2]
    )[0][0]

    return round(score * 100, 2)