"""
Challenge 1: Your First AI Agent
Build a simple agent using Strands SDK + LM Studio (runs locally!)

Instructions:
  1. Fill in the TODO sections below
  2. Run: python starter.py
  3. Make sure LM Studio server is running at http://127.0.0.1:1234
"""

# TODO 1: Import Agent from strands
from strands import Agent

# TODO 2: Import OpenAIModel from strands (LM Studio uses OpenAI-compatible API)
from strands.models.openai import OpenAIModel

# TODO 3: Create an OpenAIModel instance for LM Studio
# LM Studio provides an OpenAI-compatible API endpoint
# Set environment variables for OpenAI client configuration
import os
os.environ["OPENAI_API_KEY"] = "not-needed"  # LM Studio doesn't require a real key
os.environ["OPENAI_BASE_URL"] = "http://127.0.0.1:1234/v1"

lm_studio_model = OpenAIModel(
    model_id="google_gemma-4-e2b-it"
)

# TODO 4: Create an Agent with the lm_studio_model
agent = Agent(
    model=lm_studio_model,
    tools=[],
    system_prompt="You are a helpful assistant. Be brief."
)

# TODO 5: Ask the agent a question and print the response
print("🤖 Agent: ", end="")
response = agent("Tell me a fun fact about Python programming")
print(response)

print("\n✅ Challenge 1 complete!")
