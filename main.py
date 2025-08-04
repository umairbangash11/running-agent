import asyncio
import os
from dotenv import load_dotenv
from agents import Agent, Runner, OpenAIChatCompletionsModel
from agents.run import RunConfig
from agents import enable_verbose_stdout_logging
from openai import AsyncOpenAI

load_dotenv()

enable_verbose_stdout_logging()



# Get Gemini API Key
gemini_api_key = os.getenv("GEMINI_API_KEY")
if not gemini_api_key:
    raise ValueError("GEMINI_API_KEY not found in environment variables")

# Initialize Gemini Client
external_client = AsyncOpenAI(
    api_key=gemini_api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)

# Gemini Model Setup
model = OpenAIChatCompletionsModel(
    openai_client=external_client,
    model="gemini-2.5-flash",
)

async def main():
    agent = Agent(
    name="umair", 
    instructions="You are a helpful assistant",
    model=model
    )

    result = await Runner.run(
        agent,
        input="What is the capital of France?",
        )

    print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())


