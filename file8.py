# -------------------------
# message.stop_reason : Multi Agent Systems with Autogen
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
    system_message="You create engaging plots for stories. ")

character_agent = AssistantAgent(
    model_client=model_client, 
    name="characteragent", 
    system_message="You develop characters for stories. ")

ending_agent = AssistantAgent(
    model_client=model_client, 
    name="endingagent", 
    system_message="You create engaging endings for stories.")


team = RoundRobinGroupChat(
    [plot_agent, character_agent, ending_agent],
    max_turns=3)


from autogen_agentchat.base import TaskResult

async def main():
    async for message in team.run_stream(task="Write a poem on Spring Season"):
        if isinstance(message, TaskResult):
            print("Stop Reason:", message.stop_reason)
        else:
            print("Message:", message.content)

if __name__ == "__main__":
    asyncio.run(main())
