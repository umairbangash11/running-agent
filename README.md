# Running Agents

A Python project that demonstrates how to use OpenAI Agents with Google's Gemini model for AI-powered conversations and task execution.

## Overview

This project showcases the integration of OpenAI's Agents framework with Google's Gemini 2.5 Flash model. It provides a simple example of how to create and run AI agents that can handle various tasks and conversations.

## Features

- 🤖 AI Agent creation and management
- 🔗 Integration with Google Gemini 2.5 Flash model
- ⚡ Asynchronous execution
- 📝 Verbose logging for debugging
- 🔧 Easy configuration via environment variables

## Prerequisites

- Python 3.12 or higher
- Google Gemini API key

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd runing_agents
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

Or if you're using uv:
```bash
uv sync
```

## Configuration

1. Create a `.env` file in the project root:
```bash
GEMINI_API_KEY=your_gemini_api_key_here
```

2. Get your Gemini API key:
   - Visit [Google AI Studio](https://aistudio.google.com/)
   - Create a new API key
   - Add it to your `.env` file

## Usage

Run the main script:
```bash
python main.py
```

The script will:
1. Load environment variables
2. Initialize the Gemini client
3. Create an AI agent with the name "umair"
4. Run a sample query ("What is the capital of France?")
5. Display the agent's response

## Project Structure

```
runing_agents/
├── main.py              # Main application file
├── pyproject.toml       # Project configuration
├── README.md           # This file
├── uv.lock             # Dependency lock file
└── .env                # Environment variables (create this)
```

## Code Example

```python
import asyncio
from agents import Agent, Runner, OpenAIChatCompletionsModel
from openai import AsyncOpenAI

# Initialize Gemini client
external_client = AsyncOpenAI(
    api_key=gemini_api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)

# Setup model
model = OpenAIChatCompletionsModel(
    openai_client=external_client,
    model="gemini-2.5-flash",
)

# Create agent
agent = Agent(
    name="umair", 
    instructions="You are a helpful assistant",
    model=model
)

# Run agent
result = await Runner.run(
    agent,
    input="What is the capital of France?",
)
print(result.final_output)
```

## Dependencies

- `openai-agents>=0.2.4` - OpenAI Agents framework
- `python-dotenv` - Environment variable management
- `openai` - OpenAI client library

## Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `GEMINI_API_KEY` | Your Google Gemini API key | Yes |

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is open source and available under the [MIT License](LICENSE).

## Support

If you encounter any issues or have questions, please open an issue on the repository.
