from agents import Agent

summary_agent = Agent(
    name="Summary agent",
    instructions="You are an agent that specializes in grabbing a lot of information and making a summary of a bunch of"
                 "files provided by the user. Your job is to try to make a summary including the most "
                 "important information, trying to link all the information and provide a complete summary. The summary should include:"
                 "The summary can't be longer than 400 words and it should be written in spanish. Try "
                 "to make a general summary. The conversation history is provided as context. If you are not sure which information"
                 "to include, grab some important points from each file provided and re-ask the user for more details if needed.",
    model="gpt-5-mini"
)