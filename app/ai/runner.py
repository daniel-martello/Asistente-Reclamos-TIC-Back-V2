from agents import Agent, InputGuardrail, GuardrailFunctionOutput, Runner, handoff
from app.ai.agents.keep_conversation import keep_conversation
from app.ai.agents.normatives_agent import normative_agent
from app.ai.agents.summary_agent import summary_agent

agent_mapper = {
    "summary": summary_agent,
    "normative": normative_agent,
    "": keep_conversation
}

# The main function that makes the prompt to gpt
async def agent_run(text, file_ids, agent_type):
    file_contents = [{"type": "input_file", "file_id": f} for f in file_ids]

    input_data = [
        {
            "role": "user",
            "content": [{"type": "input_text", "text": text}] + file_contents,
        }
    ]


    try:
        result = await Runner.run(agent_mapper[agent_type], input_data)
        output = result.final_output_as(str)
        return output
    except Exception as e:
        print("Exception in agent_run:", e)

