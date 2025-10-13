from agents import Agent
from app.ai.outputs.file_contains_images import FileContainsImages

file_contains_images = Agent(
    name="Check if the pdf contains any bills images",
    instructions="""
            You are a guardrail agent. Your only job is to inspect each file and see if they are related to a complaint
            made by a user to the national organization called ENACOM from ARGENTINA
            """,
    output_type=FileContainsImages,
)