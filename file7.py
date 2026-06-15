# -------------------------
# Multi Agent Systems with Autogen
# -------------------------

import asyncio

from autogen_agentchat.agents import AssistantAgent
from autogen_ext.models.openai import OpenAIChatCompletionClient

from dotenv import load_dotenv
from autogen_agentchat.teams import RoundRobinGroupChat

load_dotenv()


model_client = OpenAIChatCompletionClient(model="gpt-4o")

plot_agent = AssistantAgent(
    model_client=model_client, 
    name="plotagent", 
    system_message="You create engaging plots for stories. Focus on Knight's journey")

character_agent = AssistantAgent(
    model_client=model_client, 
    name="characteragent", 
    system_message="You develop characters for stories. Describe the Knight's and Dragon's personalities and motivations")

ending_agent = AssistantAgent(
    model_client=model_client, 
    name="endingagent", 
    system_message="You create engaging endings for stories. Focus on the resolution of the Knight's journey")


team = RoundRobinGroupChat(
    [plot_agent, character_agent, ending_agent],
    max_turns=3)


async def multi_agent_story():
    response = await team.run(task="Create a story about a Knight's journey to defeat a Dragon")
    print(response.messages[-1].content)

if __name__ == "__main__":
    asyncio.run(multi_agent_story())
