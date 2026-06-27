from pipeline.runnable_pipeline import ResumeRunnablePipeline

resume = """
Python
Machine Learning
SQL
"""

pipeline = ResumeRunnablePipeline()

result = pipeline.invoke(

resume,

"Need Python Developer"

)

print(result)