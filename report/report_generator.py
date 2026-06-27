from utils.similarity import calculate_similarity


class ReportGenerator:

    def __init__(self):

        pass

    def generate(

            self,

            llm_response,

            resume,

            job_description

    ):

        ats = calculate_similarity(

            resume,

            job_description

        )

        report = {

            "ATS Score": ats,

            "LLM Analysis": llm_response

        }

        return report