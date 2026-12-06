# 🎁 AR FASHIONS & GIFTS – AI Customer Support Chatbot

## 1. Project Overview

AR FASHIONS & GIFTS – AI Customer Support Chatbot is a multi-agent customer support application developed using the **AutoGen Framework** and **Streamlit**.

The chatbot helps customers get information about products, shipping policies, business details and general enquiries.

It uses three AI agents working together through Selector Group Chat. MCP (Model Context Protocol) connects the AI agents with business information tools, while JSON-based memory stores previous customer conversations.

## 2. Project Objectives

- Automate customer support.
- Provide product and business information.
- Answer shipping-related questions.
- Maintain customer conversation history.
- Use multiple AI agents to handle different responsibilities.
- Integrate MCP tools for retrieving business information.

## 3. System Architecture

```text
             CUSTOMER
                 |
                 v
          STREAMLIT FRONTEND
                 |
                 v
          AUTO GEN FRAMEWORK
                 |
                 v
          SELECTOR GROUP CHAT
                 |
       +---------+----------+
       |         |          |
       v         v          v
   CUSTOMER   PRODUCT    SUPPORT
   SUPPORT    & ORDER    MANAGER
   AGENT      AGENT      AGENT
                 |
                 v
             MCP SERVER
                 |
       +---------+----------+
       |         |          |
       v         v          v
    Product   Shipping   Business
    Details   Policy     Information

                 |
                 v
           JSON MEMORY
                 |
                 v
          CUSTOMER RESPONSE
```

## 4. AI Agents

### Agent 1 – Customer Support Agent

- Handles customer greetings.
- Answers general enquiries.
- Provides customer-friendly responses.
- Directs specialist questions to the appropriate agent.

### Agent 2 – Product & Order Agent

- Handles product enquiries.
- Retrieves product information using MCP.
- Handles pricing and MOQ enquiries.
- Retrieves shipping policies.
- Uses business information tools.

### Agent 3 – Support Manager Agent

- Reviews responses from other agents.
- Provides the final customer response.
- Ensures professional and polite communication.

## 5. AutoGen Selector Group Chat

The project uses AutoGen SelectorGroupChat to coordinate the three agents.

The selector identifies the appropriate agent based on the customer's question.

Workflow:

1. Customer submits a question.
2. Selector Group Chat selects the appropriate agent.
3. The specialist agent processes the request.
4. MCP tools are used when business information is required.
5. Support Manager reviews the response.
6. Final response is displayed in Streamlit.

## 6. MCP Integration

The project integrates an MCP server to retrieve business information.

The following MCP tools are implemented:

| MCP Tool | Purpose |
|---|---|
| get_product_details | Retrieves product information |
| get_shipping_policy | Retrieves shipping policies |
| get_business_information | Retrieves business details |

## 7. Customer Memory

JSON-based memory is implemented to maintain customer conversation history.

Features:

- Saves customer questions.
- Saves chatbot responses.
- Retrieves previous conversations.
- Supports customer-specific conversation history.
- Allows customers to clear their chat history.

## 8. Frontend – Streamlit

The application uses Streamlit as its user interface.

Frontend features:

- Customer name input.
- Interactive chat interface.
- Chat history display.
- AI team information.
- MCP integration status.
- JSON memory status.
- Selector Group Chat status.
- Clear My Chat option.

## 9. Technologies Used

- Python
- AutoGen Framework
- AutoGen AgentChat
- AutoGen Extensions
- OpenAI API
- MCP (Model Context Protocol)
- Streamlit
- JSON
- VS Code

## 10. Project Folder Structure

```text
Customer Support Chatbot (Autogen)/
│
├── app.py
├── agents.py
├── memory.py
├── mcp_server.py
├── test_mcp.py
├── config.py
├── requirements.txt
├── .env
├── README.md
│
└── venv/
```

## 11. Installation and Execution

### Step 1: Create Virtual Environment

```bash
python -m venv venv
```

### Step 2: Activate Virtual Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure API Key

Create a `.env` file and configure your OpenAI API key and model name as required by `config.py`.

```env
OPENAI_API_KEY=your_openai_api_key
MODEL_NAME=gpt-4.1-mini
```

Never upload your actual API key or `.env` file to GitHub.

### Step 5: Test MCP Connection

```bash
python test_mcp.py
```

### Step 6: Run Streamlit Application

```bash
python -m streamlit run app.py
```

Open the local URL displayed in your terminal.

## 12. Testing

The application was tested with the following customer queries:

1. What products are available at AR FASHIONS & GIFTS?
2. What is your minimum order quantity?
3. What are your shipping policies?
4. Tell me about AR FASHIONS & GIFTS and its services.
5. What was my previous question about shipping?
6. Hello, how are you?

The chatbot successfully demonstrated customer support, MCP tool execution, agent coordination and conversation memory.

## 13. Expected Outcome

The project demonstrates how a multi-agent AI customer support system can automate customer enquiries using AutoGen, MCP integration, Selector Group Chat and persistent JSON memory.

## 14. Conclusion

AR FASHIONS & GIFTS AI Customer Support Chatbot demonstrates the practical implementation of a multi-agent system using the AutoGen Framework.

By combining multiple AI agents, MCP tools, customer memory and Streamlit, the application provides an organized and interactive customer support experience.

---

