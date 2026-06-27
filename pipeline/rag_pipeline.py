from pipeline.retrieval import ResumeRetriever


class RAGPipeline:

    def __init__(self):

        self.retriever = ResumeRetriever()

    def get_context(self, resume_text):

        docs = self.retriever.retrieve(resume_text)

        context = "\n\n".join(

            [

                d.page_content

                for d in docs

            ]

        )

        return context