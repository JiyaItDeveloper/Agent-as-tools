from agents import Agent,Runner
from connection import config

#define indiviual translator agents

italian_agent =Agent(
    name = "Italian Transalator",
    instructions= "You are a translator that translates English to Italian. Translate the text provided to you.",

)

Spanish_agent =Agent(
    name = "Italian Transalator",
    instructions= "You are a translator that translates English to Spanish. Translate the text provided to you.",

)

French_agent =Agent(
    name = "Italian Transalator",
    instructions= "You are a translator that translates English to French. Translate the text provided to you.",

)

# Main agent that will run the individual translator agents
main_agent =Agent(
    name ="Main translator Agent",
    instructions= """ You are a translator agent that can translate text into multiple languages.
    You will run the individual translator agents to translate the text provided to you into Italian, Spanish, and French.
    You will return the translations in a single message with the format
""",


#convert these agents as tools
tools=[italian_agent.as_tool(
    tool_name="translate_to_italian",
    tool_description="Translates English text to Italian."

)]

)

tools=[Spanish_agent.as_tool(
    tool_name="translate_to_italian",
    tool_description="Translates English text to Spanish."

)]


tools=[French_agent.as_tool(
    tool_name="translate_to_italian",
    tool_description="Translates English text to French."

)]

#Example text to translate
result =Runner.run_sync(Spanish_agent, "Translate 'Hello, how are you?' into spenish.",run_config=config)

print(result.final_output)