# -------------------------
# Selector Group Chat
# -------------------------

import asyncio

from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.conditions import TextMentionTermination
from autogen_ext.models.openai import OpenAIChatCompletionClient
from autogen_agentchat.conditions import MaxMessageTermination

from dotenv import load_dotenv
from autogen_agentchat.teams import RoundRobinGroupChat, SelectorGroupChat
from autogen_agentchat.ui import Console


load_dotenv()


model_client = OpenAIChatCompletionClient(model="gpt-4o")


planning_agent = AssistantAgent(
    name='PlanningAgent',
    description='An agent for planning tasks, this agent should be the first to engage when given a new task.',
    model_client=model_client,
    system_message='''
You are a planning agent.

Your job is to break down complex tasks into smaller, manageable subtasks.

Your team members are:
    WebSearchAgent : Searches for information.
    DataAnalystAgent : Performs calculations.

You only plan and delegate tasks - you do not execute them yourself.

When assigning tasks, use the below format:
1. <agent> : <task>

After all the tasks are completed, summarize the findings and end with "TERMINATE"
'''
)

def search_web_tool(query:str) -> str:
    # Simulate a web search
    if "2006-2007" in query:
        return """Here are the total points scored by Miami Heat players in the 2006-2007 season:
Udonis Haslem: 844 points
Dwyane Wade: 1397 points
James Posey: 550 points
...
"""
    elif "2007-2008" in query:
        return "The number of total rebounds for Dwyane Wade in the Miami Heat season 2007-2008 is 214."
    elif "2008-2009" in query:
        return "The number of total rebounds for Dwyane Wade in the Miami Heat season 2008-2009 is 398."
    return "No data found."


web_search_agent = AssistantAgent(
    name='WebSearchAgent',
    description='An agent for searching the web for information.',
    model_client=model_client,
    tools=[search_web_tool],
    system_message='''
You are a web search agent.
Your only tool is search_web_tool - use it to find the information you need.

You make only one search call at a time.

Once you have the results, you never do calculations or data analysis on them.
You only return the results of the search.
    '''
)



def percentage_change_tool(old_value: float, new_value: float) -> str:
    if old_value == 0:
        return "Cannot calculate percentage change from zero."
    change = ((new_value - old_value) / abs(old_value)) * 100
    return f"The percentage change from {old_value} to {new_value} is {change:.2f}%."

data_analyst_agent = AssistantAgent(
    name='DataAnalystAgent',
    description='An agent for performing calculations and data analysis.',
    model_client=model_client,
    tools=[percentage_change_tool],
    system_message='''
        You are a data analyst agent.
        Given the tasks you have been assigned, you should analyze the data and provide results using the tools provided.

        If you have not seen the data, ask for it.
    ''',
)

text_mention_termination = TextMentionTermination("TERMINATE")
max_messages_termination = MaxMessageTermination(max_messages=20)
combined_termination_conditions = text_mention_termination | max_messages_termination


custom_selector_prompt = '''
Select an agent to perform the task.

{roles}

Current conversation history :
{history}

Read the above conversation, then select an agent from {participants} to perform the next task.
Make sure that the planning agent has assigned task before other agents start working.
Only Select one agent.
'''


selector_team = SelectorGroupChat(
    model_client=model_client,
    participants=[planning_agent, web_search_agent, data_analyst_agent],
    selector_prompt=custom_selector_prompt,
    termination_condition=combined_termination_conditions,
    allow_repeated_speaker=True
)

task = "Who was the Miami Heat player with the most points in the 2006-2007 season, and what was the percentage change in his total rebounds from the 2007-2008 season to the 2008-2009 season? "


async def main():
    await Console(selector_team.run_stream(task=task))


if __name__ == "__main__":
    asyncio.run(main())

