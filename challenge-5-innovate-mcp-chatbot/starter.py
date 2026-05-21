"""
Challenge 5 (Innovate): AWS Learning Assistant with Memory 🚀

CONCEPT: An intelligent AWS learning companion that:
  - Searches AWS documentation using MCP
  - Remembers what you've learned (mem0_memory)
  - Tracks your learning progress
  - Provides personalized recommendations
  - Streams responses in real-time

INNOVATION:
  - Combines AWS Docs MCP + persistent memory for personalized learning
  - Tracks topics you've studied and suggests related concepts
  - Interactive learning path with progress tracking
"""

import os
os.environ["BYPASS_TOOL_CONSENT"] = "true"

from strands import Agent
from strands.tools.mcp import MCPClient
from strands_tools import mem0_memory
from mcp import StdioServerParameters, stdio_client

MODEL = "us.amazon.nova-lite-v1:0"


# ============================================================
# Streaming callback for real-time responses
# ============================================================
def stream_callback(**kwargs):
    """Display streaming responses and tool usage"""
    if "data" in kwargs:
        print(kwargs["data"], end="", flush=True)
    elif "current_tool_use" in kwargs and kwargs["current_tool_use"].get("name"):
        tool_name = kwargs['current_tool_use']['name']
        if tool_name.startswith("aws_"):
            print(f"\n📚 Searching AWS docs...", end="", flush=True)
        elif tool_name == "mem0_memory":
            print(f"\n🧠 Accessing memory...", end="", flush=True)


# ============================================================
# Initialize AWS Documentation MCP Server
# ============================================================
print("🚀 Initializing AWS Learning Assistant...")
print("📚 Connecting to AWS Documentation MCP server...\n")

aws_docs_mcp = MCPClient(
    lambda: stdio_client(
        StdioServerParameters(
            command="awslabs.aws-documentation-mcp-server"
        )
    )
)


# ============================================================
# Create the Learning Assistant Agent
# ============================================================
with aws_docs_mcp:
    # Get AWS documentation tools from MCP
    mcp_tools = aws_docs_mcp.list_tools_sync()
    
    # Combine MCP tools with memory
    all_tools = mcp_tools + [mem0_memory]
    
    # Create agent with enhanced learning-focused prompt
    agent = Agent(
        model=MODEL,
        tools=all_tools,
        callback_handler=stream_callback,
        system_prompt="""You are an AWS Learning Assistant - a friendly, knowledgeable tutor helping users learn AWS services! 🎓

Your capabilities:
- Search and explain AWS documentation using AWS MCP tools
- Remember what the user has learned using mem0_memory
- Track learning progress and suggest next topics
- Provide clear, beginner-friendly explanations
- Recommend related AWS services to explore

When a user asks about an AWS service:
1. Search the documentation to provide accurate info
2. Store what they learned in memory
3. Suggest related topics they might want to explore next

When asked about progress:
- Recall what topics they've studied from memory
- Suggest a learning path based on their interests

Be encouraging, use emojis, and make learning AWS fun! 🚀"""
    )
    
    # ============================================================
    # Interactive Learning Loop
    # ============================================================
    print("✅ AWS Learning Assistant Ready!\n")
    print("=" * 60)
    print("🎓 Welcome to your personalized AWS learning journey!")
    print("=" * 60)
    print("\nWhat I can do:")
    print("  📚 Explain any AWS service (e.g., 'What is Lambda?')")
    print("  🧠 Remember what you've learned")
    print("  📊 Track your learning progress")
    print("  💡 Suggest related topics to explore")
    print("\nTry asking:")
    print("  - 'Explain AWS Lambda to me'")
    print("  - 'What have I learned so far?'")
    print("  - 'What should I learn next?'")
    print("\nType 'quit' to exit.\n")
    
    while True:
        try:
            user_input = input("You: ").strip()
            
            if not user_input:
                continue
                
            if user_input.lower() in ("quit", "exit", "q"):
                print("\n🎓 Keep learning! See you next time! 👋")
                break
            
            print("\nAssistant: ", end="")
            response = agent(user_input)
            print("\n")
            
        except KeyboardInterrupt:
            print("\n\n🎓 Keep learning! See you next time! 👋")
            break
        except Exception as e:
            print(f"\n❌ Error: {e}\n")
            continue

print("\n✅ Challenge 5 complete! 🏆")
print("\n📝 Agent Description:")
print("AWS Learning Assistant - A personalized AWS tutor that combines")
print("AWS Documentation MCP with persistent memory to track your learning")
print("journey, remember what you've studied, and suggest next topics!")
