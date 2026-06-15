# -------------------------
# Structured Output with Autogen
# -------------------------

import asyncio

from autogen_agentchat.agents import AssistantAgent
from autogen_ext.models.openai import OpenAIChatCompletionClient

from dotenv import load_dotenv, main
load_dotenv()

from pydantic import BaseModel

class PlanetInfo(BaseModel):
    name: str
    diameter_km: float
    mass_kg: float
    distance_from_sun_km: float

model_client = OpenAIChatCompletionClient(model="gpt-4o", response_format=PlanetInfo)
agent = AssistantAgent(model_client=model_client, name="Assistant", system_message="You are a helpful assistant.")

async def structured_output():
    response = await agent.run(task="Provide information about the planet Mars")
    print(response.messages[-1].content)


if __name__ == "__main__":
    asyncio.run(structured_output())
    



