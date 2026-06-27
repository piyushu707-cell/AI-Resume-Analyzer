from langchain_core.prompts import ChatPromptTemplate

from config.prompt import SYSTEM_PROMPT


def get_prompt():

    prompt = ChatPromptTemplate.from_messages(

        [

            (
                "system",
                SYSTEM_PROMPT
            ),

            (

                "human",

                """

Retrieved Resume Context

{context}

--------------------------------------

Uploaded Resume

{resume}

--------------------------------------

Job Description

{job_description}

Generate a complete ATS Report.

"""

            )

        ]

    )

    return prompt