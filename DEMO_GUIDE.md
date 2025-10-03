# ADK JSON Handover Demo - Quick Start Guide

## 🌐 Access the Demo

**Live Demo URL:** https://8000-isua62cr98p416je7f1wb-8454c84a.manusvm.computer

## 📋 Sample Queries to Try

### Basic Profile Queries
```
Tell me about Alice Johnson
Who is Bob Smith?
Get me Carol Martinez's profile
Show me David Chen's information
```

### Specific Field Queries
```
What projects is Alice working on?
What are Bob's skills?
What department is Carol in?
When did David join the company?
Is Alice's account active?
What is Bob's email address?
What role does Carol have?
```

### Multiple Users
```
Compare Alice and Bob's skills
Who works in the Engineering department?
Which users are active?
```

## 🔍 Understanding the Flow

### 1. User Query
You type: "Tell me about Alice Johnson"

### 2. Main Agent Processing
The `user_profile_agent` receives the query and decides to use the `profile_fetcher` tool.

### 3. Sub-Agent Invocation
The `profile_fetcher_agent` is called with the user's name.

### 4. JSON Response (Sub-Agent)
The sub-agent returns structured JSON:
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

### 5. Main Agent Response
The main agent receives the JSON and formats it naturally:
```
Alice Johnson is a Senior Data Scientist in the AI Research department. 
She has expertise in Python, TensorFlow, NLP, and Deep Learning. 
Currently, she's working on the Chatbot Enhancement and Sentiment 
Analysis projects. Her account is active, and she joined the company 
on March 15, 2022.
```

## 👥 Available Mock Users

| User ID | Name | Role | Department | Status |
|---------|------|------|------------|--------|
| U001 | Alice Johnson | Senior Data Scientist | AI Research | Active |
| U002 | Bob Smith | Product Manager | Product | Active |
| U003 | Carol Martinez | DevOps Engineer | Engineering | Active |
| U004 | David Chen | UX Designer | Design | Inactive |

## 🎯 Key Features Demonstrated

### 1. Structured Output with Pydantic
```python
profile_fetcher_agent = LlmAgent(
    name="profile_fetcher",
    output_schema=UserProfile,  # Pydantic model
    output_key="user_profile_data"
)
```

### 2. Agent as Tool
```python
profile_fetcher_tool = AgentTool(agent=profile_fetcher_agent)

user_profile_agent = LlmAgent(
    name="user_profile_agent",
    tools=[profile_fetcher_tool]  # Sub-agent as tool
)
```

### 3. JSON Handover
- Sub-agent enforces JSON structure via `output_schema`
- Main agent receives validated JSON data
- Main agent processes and presents data naturally

## 🔧 Technical Details

### Architecture Pattern
```
┌─────────────────────────────────┐
│  User Profile Agent (Main)      │
│  - Handles user interactions    │
│  - Uses sub-agent as tool       │
└────────────┬────────────────────┘
             │
             │ AgentTool invocation
             │
             ▼
┌─────────────────────────────────┐
│  Profile Fetcher (Sub-Agent)    │
│  - Returns structured JSON      │
│  - Uses output_schema           │
└─────────────────────────────────┘
```

### Code Structure
```
user_profile_agent/
├── agent.py                    # Main agent
└── sub_agents/
    └── profile_fetcher/
        ├── agent.py            # Sub-agent
        └── schema.py           # Pydantic models
```

## 💡 Extending the Demo

### Add More Users
Edit `user_profile_agent/sub_agents/profile_fetcher/agent.py` and add more users to the mock database.

### Add More Fields
Edit `user_profile_agent/sub_agents/profile_fetcher/schema.py` to add more fields to the `UserProfile` model.

### Add More Sub-Agents
Create additional sub-agents for different data sources:
- `project_fetcher_agent` - Get project details
- `department_fetcher_agent` - Get department info
- `skills_analyzer_agent` - Analyze skill gaps

### Use Real Database
Replace the mock data with actual database queries using tools like:
- BigQuery
- PostgreSQL
- MongoDB

## 📚 Resources

- **ADK Documentation:** https://google.github.io/adk-docs/
- **Multi-Agent Guide:** https://google.github.io/adk-docs/agents/multi-agents/
- **Structured Output:** https://google.github.io/adk-docs/agents/llm-agents/
- **GitHub Samples:** https://github.com/google/adk-samples

## 🐛 Troubleshooting

### Agent not responding
- Check the console for errors
- Verify API key is set correctly
- Ensure the model name is valid

### JSON parsing errors
- Check the Pydantic schema matches the output
- Verify the sub-agent instructions are clear

### Tool not being called
- Check the main agent's instructions
- Ensure the tool description is clear
- Verify the tool is in the tools list

## 🎓 Learning Points

1. **Pydantic Models** enforce structured output
2. **AgentTool** wraps agents as callable tools
3. **output_schema** ensures JSON compliance
4. **output_key** stores results in session state
5. **Multi-agent systems** enable modular design

---

**Enjoy exploring the demo!** 🚀
