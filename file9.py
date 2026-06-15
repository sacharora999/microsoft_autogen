# -------------------------
# Selector Group Chat
# -------------------------

import asyncio

from autogen_agentchat.agents import AssistantAgent
from autogen_ext.models.openai import OpenAIChatCompletionClient

from dotenv import load_dotenv
from autogen_agentchat.teams import RoundRobinGroupChat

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

