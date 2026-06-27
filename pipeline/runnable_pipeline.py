from langchain_core.runnables import (
    RunnableLambda,
    RunnableParallel
)

from langchain_core.output_parsers import StrOutputParser

from llm.llm import get_llm

from llm.chains import get_prompt

from pipeline.rag_pipeline import RAGPipeline


class ResumeRunnablePipeline:

    def __init__(self):

        self.rag = RAGPipeline()

        self.prompt = get_prompt()

        self.llm = get_llm()

        self.parser = StrOutputParser()

    def build_pipeline(self):

        retrieve_context = RunnableLambda(

            lambda x: {

                **x,

                "context":

                self.rag.get_context(

                    x["resume"]

                )

            }

        )

        parallel = RunnableParallel(

            resume=lambda x: x["resume"],

            job_description=lambda x: x["job_description"],

            context=lambda x: x["context"]

        )

        chain = (

            retrieve_context

            | parallel

            | self.prompt

            | self.llm

            | self.parser

        )

        return chain

    def invoke(

        self,

        resume,

        job_description=""

    ):

        pipeline = self.build_pipeline()

        response = pipeline.invoke(

            {

                "resume": resume,

                "job_description": job_description

            }

        )

        return response