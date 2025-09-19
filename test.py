from agents import Agent, InputGuardrail, GuardrailFunctionOutput, Runner, handoff
from agents.exceptions import InputGuardrailTripwireTriggered

from ai.agents.analize_bills import analize_bills_agent
from ai.guardrails.bills_guardrail import file_contains_images
from ai.outputs.file_contains_images import FileContainsImages
from pdf2image import convert_from_path
import pytesseract
from pytesseract import Output
from PIL import Image
import asyncio
from openai import OpenAI
client = OpenAI()
import boto3
s3 = boto3.client("s3")


# I need to add the agt parameter to the guardrail function even if I don't use it for not to brake
async def check_for_images_in_file(ctx, agt, input_data):
    result = await Runner.run(file_contains_images, input_data, context=ctx.context)
    final_output = result.final_output_as(FileContainsImages)
    return GuardrailFunctionOutput(
        output_info=final_output,
        tripwire_triggered=not final_output.does_file_contain_images,
    )



pdf_agent_reader = Agent(
    name="Base Agent",
    handoff_description="Specialist agent for grabbing information from pdfs",
    instructions="You are an agent that will receive a pdf file that contains information about a complaint "
                 ". You need to analyze the information, grab the important points and make a summary in spanish.",
)

triage2_agent = Agent(
    name="Bill analyzer agent",
    instructions="You are an agent that will receive text extracted from a PDF file related to a bill "
                 "You need to analyze the information, grab the important points and make a summary in spanish. ",
)

summary_agent = Agent(
    name="Summary agent",
    instructions="You are an agent that specializes in grabbing a lot of information and making a summary of a bunch of"
                 "text extracted from different files."
                 "First:  You are going to do is grab each file separately and determine which agent to use based on the file you are going to be analyzing"
                 "Second : Once you have grabbed the information from all the files "
                 "your job is to try to make a summary including the most "
                 "important information, trying to link all the information and provide the summary. The summary should include:"
                 "The person making the complaint, the service affected, check for observations the user has entered if it has provide any and very important,"
                 "relation of the person with the bill provided if there was information about a bill provided."
                 "In case the input doesn't include something that says 'Extracted data from the bill provided:' you shoud highlight that the "
                 "user didn't provided a bill. The summary can't be longer than 400 words and it should be written in spanish. Try "
                 "to make a general summary.",
)

triage_agent = Agent(
    name='Triage agent',
    instructions="You determine which agent to use based on the type of file attached to the question",
    handoffs=[analize_bills_agent, pdf_agent_reader],
    input_guardrails=[
        InputGuardrail(guardrail_function=check_for_images_in_file),
    ],
)



async def makeRun(text, file_ids):
    results = []

    for file_id in file_ids:
        input_data = [
            {
                "role": "user",
                "content": [{"type": "input_file", "file_id": file_id}],

            }
        ]
        try:
            guardrail_result = await Runner.run(pdf_agent_reader, input_data)
            results.append(guardrail_result.final_output_as(str))
        except InputGuardrailTripwireTriggered as e:
            # In this case it's because the file contains the images
            pages = convert_from_path('local_copy.pdf', dpi=600)
            all_text = ""
            for page_num, page in enumerate(pages, start=1):
                text = pytesseract.image_to_string(page, lang="spa")
                all_text += f"\n--- Page {page_num} ---\n{text}"

            analysis_input = [
                {
                    "role": "user",
                    "content": [{"type": "input_text", "text": all_text}],
                }
            ]
            result = await Runner.run(triage2_agent, analysis_input)
            results.append("Extracted data from the bill provided:" + result.final_output_as(str))

    summary_input = [
        {
            "role": "user",
            "content": "Summarize the following results:\n" + "\n\n".join(results),
        }
    ]

    summary_result = await Runner.run(summary_agent, summary_input)
    final_summary = summary_result.final_output_as(str)

    print(final_summary)


async def summaryRun(text, file_ids):
    results = []

    for file_id in file_ids:
        input_data = [
            {
                "role": "user",
                "content": [{"type": "input_file", "file_id": file_id}],

            }
        ]
        try:
            guardrail_result = await Runner.run(triage_agent, input_data)
            results.append(guardrail_result.final_output_as(str))
        except InputGuardrailTripwireTriggered as e:
            print(e)

    summary_input = [
        {
            "role": "user",
            "content": "Summarize the following results:\n" + "\n\n".join(results),
        }
    ]

    summary_result = await Runner.run(summary_agent, summary_input)
    final_summary = summary_result.final_output_as(str)

    print(final_summary)

# Run the async function properly
if __name__ == "__main__":
    asyncio.run(summaryRun('', ['file-4KvP9ifJqoeVS6Qq46gaTP', 'file-TCpRyw1EDexTzCNEnwmxLE',
                             'file-MWqdfBWN2GojKGRc3Wd8KE']))
