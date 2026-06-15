# -------------------------
# TextMessage with Autogen Agent
# -------------------------

from autogen_agentchat.agents import AssistantAgent
from autogen_ext.models.openai import OpenAIChatCompletionClient

from dotenv import load_dotenv
load_dotenv()

from autogen_agentchat.messages import TextMessage, MultiModalMessage
from autogen_core import Image as AGImage
from PIL import Image
from io import BytesIO
import requests
import asyncio


model_client = OpenAIChatCompletionClient(model="gpt-4o")

agent = AssistantAgent(model_client=model_client, name="Assistant", system_message="You are a helpful assistant.")

async def test_text_message():
    test_msg = TextMessage(content="What is the capital of France?", source='user')
    response = await agent.run(task=test_msg)
    print(response.messages[-1].content)


if __name__ == "__main__":
    asyncio.run(test_text_message())