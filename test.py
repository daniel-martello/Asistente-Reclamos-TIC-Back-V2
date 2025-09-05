from dataclasses import field

from agents import Agent, InputGuardrail, GuardrailFunctionOutput, Runner
from agents.exceptions import InputGuardrailTripwireTriggered
from ai.guardrails.bills_guardrail import file_contains_images
from ai.outputs.file_contains_images import FileContainsImages

# I need to add the agt parameter to the guardrail function even if I don't use it for not to brake
async def enacom_guardrail(ctx, agt, input_data):
    result = await Runner.run(file_contains_images, input_data, context=ctx.context)
    final_output = result.final_output_as(FileContainsImages)
    return GuardrailFunctionOutput(
        output_info=final_output,
        tripwire_triggered=not final_output.does_file_contain_images,
    )



triage_agent = Agent(
    name="Base Agent",
    instructions="You are an agent that will check all of the information from the pdfs and return a "
                 "brief summary of the most important information.",
    input_guardrails=[
        InputGuardrail(guardrail_function=enacom_guardrail),
    ],
)

async def makeRun(text, files):
    file_contents = [{"type": "input_file", "file_id": f} for f in files]

    input_data = [
        {
            "role": "user",
            "content": [{"type": "input_text", "text": text}] + file_contents,
        }
    ]

    # You can keep this mock if you want
    mock_input_data = [
        {
            "role": "user",
            "content": [
                {"type": "input_text", "text": 'hola'},
                {"type": "input_file", "file_id": "file-Ey311UP9VjmSeMYezdk2gY"},
            ],
        }
    ]

    try:
        result = await Runner.run(triage_agent, input_data)
        output = result.final_output_as(str)  # <-- await if it's async
        return output
    except InputGuardrailTripwireTriggered as e:
        print("Guardrail blocked this input:", e.guardrail_result.output.output_info.reasoning)

# Run the async function properly
# if __name__ == "__main__":
#     asyncio.run(makeRun('hola', ['file-Ey311UP9VjmSeMYezdk2gY']))