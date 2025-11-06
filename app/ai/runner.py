from openai.types.responses import ResponseTextDeltaEvent

from agents import Agent, InputGuardrail, GuardrailFunctionOutput, Runner, handoff, FileSearchTool
from app.ai.agents.file_lookup_agent import file_lookup_agent
from app.ai.agents.normatives_agent import normative_agent
from app.ai.agents.reasoning_agent import reasoning_agent
from app.ai.agents.summary_agent import summary_agent
from openai import OpenAI
import os

from app.redis.redis import get_redis

client = OpenAI()


def create_agent(vector_store_id: str, agent_type: str):
    if agent_type == "summary":
        return Agent(name=summary_agent["name"], instructions=summary_agent["instructions"], model="gpt-5-mini", tools=[get_file_search_tool([vector_store_id])])
    elif agent_type == "":
        return Agent(name=reasoning_agent["name"], instructions=reasoning_agent["instructions"], model="gpt-5-mini", tools=[get_file_search_tool([vector_store_id])])
    elif agent_type == "file_lookup_agent":
        return Agent(name=file_lookup_agent["name"], instructions=file_lookup_agent["instructions"], model="gpt-5-mini")
    elif agent_type == "normative":
        return Agent(name=normative_agent["name"], instructions=normative_agent["instructions"], model="gpt-5-mini", tools=[get_file_search_tool([vector_store_id, os.getenv("VECTOR_STORE_ID")])])


def get_file_search_tool(vector_store_ids):

    return FileSearchTool(
            vector_store_ids=vector_store_ids,
    )


# The main function that makes the prompt to gpt
async def agent_run(text, file_ids, agent_type, chat_id, vector_store_id):

    input_data = [
        {
            "role": "user",
            "content": [{"type": "input_text", "text": text}],
        }
    ]


    try:
        if agent_type != "summary":
            result = Runner.run_streamed(create_agent(vector_store_id, agent_type), input_data)
            r = await get_redis()
            message = ""
            async for event in result.stream_events():
                if event.type == "raw_response_event" and isinstance(event.data, ResponseTextDeltaEvent):
                    delta = event.data.delta
                    await r.publish(f"message:{chat_id}", delta)
                    message += delta
            await r.publish(f"message:{chat_id}", "__DONE__")
            return message
        else:
            result = await Runner.run(create_agent(vector_store_id, agent_type), input_data)
            output = result.final_output_as(str)
            return output

    except Exception as e:
        print("Exception in agent_run:", e)


def create_vector_store(name):
    try:
        vector_store = client.vector_stores.create(
            name=name
        )
        vector_store_id = vector_store.id

        return vector_store_id

    except Exception as e:
        print("Error creating vector store:", e)
        return None
