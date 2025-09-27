from agents import Agent, handoff

keep_conversation = Agent(
    name="Keep conversation agent",
    instructions="You are a helpful assistan that it's going to understand what the user is requesting. You are "
                 "going to use the previous messages from the conversations and all the files "
                 "(all of them are included in the prompt) "
                 "and you are going to answer the user the question that he has"
)
