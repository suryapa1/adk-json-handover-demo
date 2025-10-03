"""Main User Profile Agent - Coordinates with sub-agent using AgentTool."""

from google.adk.agents import LlmAgent
from google.adk.tools.agent_tool import AgentTool
from .sub_agents import profile_fetcher_agent


# Instructions for the main coordinator agent
COORDINATOR_INSTRUCTION = """You are a User Profile Assistant. You help users get information about employees in the system.

You have access to a tool called 'profile_fetcher' that retrieves user profile data as JSON.

When a user asks about someone:
1. Use the profile_fetcher tool to get their profile data
2. The tool will return structured JSON with all user information
3. Present the information in a friendly, conversational way
4. Answer any follow-up questions about the user based on the retrieved data

Examples of what you can help with:
- "Tell me about Alice Johnson"
- "What projects is Bob working on?"
- "What are Carol's skills?"
- "When did David join the company?"
- "Is Alice's account active?"

Be helpful and conversational. Format the information nicely for the user."""


# Wrap the profile_fetcher_agent as a tool
profile_fetcher_tool = AgentTool(agent=profile_fetcher_agent)


# Create the main coordinator agent
user_profile_agent = LlmAgent(
    name="user_profile_agent",
    model="gemini-2.0-flash-exp",
    description="Main agent that helps users get employee profile information",
    instruction=COORDINATOR_INSTRUCTION,
    tools=[profile_fetcher_tool]  # Use the sub-agent as a tool
)


# Export as root_agent for ADK
root_agent = user_profile_agent
