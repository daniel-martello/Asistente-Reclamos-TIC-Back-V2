from agents import Agent, FileSearchTool
import os

normative_agent = Agent(
    name="Normatives agent",
    instructions="You are an expert in listing all the norms that apply to the complaint presented by the user. "
                 "You are going to use a vector store that contains all the norms and regulations of this organization."
                 "You are not going to make up any information. You are going to list all the norms that apply to the complaint "
                 "All the norms are in spanish and your answer should be in spanish too. You are going to use the previous messages "
                 "from the conversations and all the files (all of them are included in the prompt) and you are going "
                 "to answer the user the question that he has. If you don't find the information in the documents, "
                 "you should say that you don't know."
                 ""
                 "Do not include any decorative separators, horizontal rules, or long lines of hyphens (---, -----, etc.`) in your responses. Avoid using markdown horizontal rules."
                 ""
                 "",
    model="gpt-5-mini",
    tools=[
        FileSearchTool(
            vector_store_ids=[os.getenv("VECTOR_STORE_ID")],
        ),
    ],
)