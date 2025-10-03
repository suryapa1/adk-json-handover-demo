# ADK JSON Handover Demo

This project demonstrates a **two-agent architecture** using Google's Agent Development Kit (ADK), where a sub-agent returns structured JSON responses that are handed over to a main agent.

## Architecture

```
┌─────────────────────────────────────┐
│   User Profile Agent (Main Agent)  │
│                                     │
│  - Coordinates user interactions    │
│  - Uses sub-agent as a tool         │
│  - Presents data conversationally   │
└──────────────┬──────────────────────┘
               │
               │ Uses AgentTool
               │
               ▼
┌─────────────────────────────────────┐
│  Profile Fetcher (Sub-Agent)        │
│                                     │
│  - Fetches user profile data        │
│  - Returns structured JSON          │
│  - Uses Pydantic output_schema      │
└─────────────────────────────────────┘
```

## Key Features

### 1. **Sub-Agent with Structured JSON Output**
The `profile_fetcher_agent` uses:
- **`output_schema`**: Pydantic `UserProfile` model enforces JSON structure
- **`output_key`**: Automatically stores result in session state
- Returns consistent, validated JSON data

### 2. **Main Agent with AgentTool**
The `user_profile_agent`:
- Wraps the sub-agent using `AgentTool`
- Invokes sub-agent like any other tool
- Receives JSON response from sub-agent
- Processes and presents data conversationally

### 3. **JSON Handover Pattern**
1. User asks: "Tell me about Alice Johnson"
2. Main agent calls `profile_fetcher` tool
3. Sub-agent returns structured JSON:
   ```json
   {
     "user_id": "U001",
     "name": "Alice Johnson",
     "email": "alice.johnson@techcorp.com",
     "role": "Senior Data Scientist",
     "department": "AI Research",
     "skills": ["Python", "TensorFlow", "NLP", "Deep Learning"],
     "projects": ["Chatbot Enhancement", "Sentiment Analysis"],
     "status": "active",
     "joined_date": "2022-03-15",
     "last_login": "2025-10-02T09:15:00Z"
   }
   ```
4. Main agent receives JSON and presents it naturally to the user

## Project Structure

```
adk-json-handover-demo/
├── user_profile_agent/
│   ├── __init__.py
│   ├── agent.py                    # Main coordinator agent
│   └── sub_agents/
│       ├── __init__.py
│       └── profile_fetcher/
│           ├── __init__.py
│           ├── agent.py            # Sub-agent with JSON output
│           └── schema.py           # Pydantic models
├── pyproject.toml
├── .env.example
└── README.md
```

## Setup Instructions

### Prerequisites
- Python 3.11+
- Poetry (for dependency management)
- Google Cloud Project (or Gemini API key)

### Installation

1. **Clone or navigate to this directory**:
   ```bash
   cd adk-json-handover-demo
   ```

2. **Install dependencies**:
   ```bash
   poetry install
   ```

3. **Set up environment variables**:
   ```bash
   cp .env.example .env
   # Edit .env and add your credentials
   ```

4. **Configure Google Cloud** (Option A - Recommended):
   ```bash
   # Set your project ID
   export GOOGLE_CLOUD_PROJECT="your-project-id"
   export GOOGLE_CLOUD_LOCATION="us-central1"
   
   # Authenticate
   gcloud auth application-default login
   ```

   **OR use Gemini API** (Option B):
   ```bash
   export GOOGLE_API_KEY="your-api-key"
   ```

## Running the Demo

### Option 1: ADK Web UI (Recommended)

Launch the interactive web interface:

```bash
poetry run adk web
```

Then open your browser to the URL shown (typically `http://localhost:8000`).

**Try these queries:**
- "Tell me about Alice Johnson"
- "What projects is Bob working on?"
- "What are Carol's skills?"
- "When did David join the company?"
- "Is Alice's account active?"

### Option 2: Command Line

Run the agent from the command line:

```bash
poetry run adk run . --query "Tell me about Alice Johnson"
```

### Option 3: Python Script

Create a test script:

```python
from user_profile_agent import root_agent
from google.adk.sessions import InMemorySession

# Create a session
session = InMemorySession()

# Run the agent
async def test_agent():
    response = await root_agent.run_async(
        user_message="Tell me about Alice Johnson",
        session=session
    )
    print(response)

# Run it
import asyncio
asyncio.run(test_agent())
```

## How It Works

### 1. Pydantic Schema Definition

```python
class UserProfile(BaseModel):
    user_id: str = Field(description="Unique user identifier")
    name: str = Field(description="Full name of the user")
    email: str = Field(description="Email address")
    # ... more fields
```

### 2. Sub-Agent with output_schema

```python
profile_fetcher_agent = LlmAgent(
    name="profile_fetcher",
    model="gemini-2.0-flash-exp",
    instruction=PROFILE_FETCHER_INSTRUCTION,
    output_schema=UserProfile,  # Enforces JSON output
    output_key="user_profile_data"  # Stores in session state
)
```

### 3. Main Agent with AgentTool

```python
# Wrap sub-agent as a tool
profile_fetcher_tool = AgentTool(agent=profile_fetcher_agent)

# Main agent uses it
user_profile_agent = LlmAgent(
    name="user_profile_agent",
    model="gemini-2.0-flash-exp",
    instruction=COORDINATOR_INSTRUCTION,
    tools=[profile_fetcher_tool]  # Sub-agent as tool
)
```

## Mock Data

The demo includes 4 mock users:
- **Alice Johnson** (U001) - Senior Data Scientist
- **Bob Smith** (U002) - Product Manager  
- **Carol Martinez** (U003) - DevOps Engineer
- **David Chen** (U004) - UX Designer (inactive)

## Key ADK Concepts Demonstrated

1. **Structured Output**: Using `output_schema` with Pydantic models
2. **Agent as Tool**: Using `AgentTool` to wrap agents
3. **Multi-Agent System**: Coordinator pattern with delegation
4. **State Management**: Using `output_key` for session state
5. **JSON Handover**: Clean data exchange between agents

## Extending the Demo

You can extend this demo by:

1. **Adding a database**: Replace mock data with real database queries
2. **More sub-agents**: Add agents for different data sources
3. **Complex workflows**: Use `SequentialAgent` or `ParallelAgent`
4. **Input validation**: Add `input_schema` to sub-agent
5. **Error handling**: Add try-catch and fallback logic

## Troubleshooting

### "Module not found" errors
```bash
poetry install
```

### Authentication issues
```bash
gcloud auth application-default login
```

### Port already in use
```bash
poetry run adk web --port 8080
```

## Resources

- [ADK Documentation](https://google.github.io/adk-docs/)
- [ADK Python GitHub](https://github.com/google/adk-python)
- [ADK Samples](https://github.com/google/adk-samples)
- [Multi-Agent Systems Guide](https://google.github.io/adk-docs/agents/multi-agents/)

## License

Apache 2.0 - See LICENSE file for details
