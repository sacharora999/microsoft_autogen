# --------------------------------------------------
# Tools with Autogen Agent
# --------------------------------------------------

import os
import aiohttp
from autogen_agentchat.messages import TextMessage
from dotenv import load_dotenv

from autogen_agentchat.agents import AssistantAgent
from autogen_ext.models.openai import OpenAIChatCompletionClient
from autogen_core import CancellationToken


load_dotenv()

async def get_weather(location: str):
    """
    Get current weather for a location.
    """

    url = (
        f"http://api.weatherapi.com/v1/current.json"
        f"?key={os.getenv('WEATHER_API_KEY')}"
        f"&q={location}&aqi=no"
    )

    async with aiohttp.ClientSession() as session:
        async with session.get(url, timeout=10) as response:
            response.raise_for_status()
            data =  await response.json()
            return {
            "location": data["location"]["name"],
            "temperature_c": data["current"]["temp_c"],
            "condition": data["current"]["condition"]["text"],
            "humidity": data["current"]["humidity"],
            "wind_kph": data["current"]["wind_kph"],
            }


model_client = OpenAIChatCompletionClient(
    model="gpt-4o",
    api_key=os.getenv("OPENAI_API_KEY")
)

agent = AssistantAgent(
    name="Assistant",
    model_client=model_client,
    system_message="You are a helpful weather assistant.",
    tools=[get_weather],
)

# async def assistant_run():
#     response = await agent.on_messages(
#         messages=[TextMessage(content="What is the weather in Mumbai?", source='user')],
#         cancellation_token=CancellationToken()
#     )   

#     print(response.inner_messages)
#     print('-----------------------')
#     print(response.chat_message)


async def main():
    response = await agent.run(
        task="What is the weather in Mumbai?"
    )

    print(response.messages[-1].content)

if __name__ == "__main__":
    import asyncio

    async def _entry():
        await main()
        # await assistant_run()

    asyncio.run(_entry())