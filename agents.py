
import os
import sys

from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.conditions import (
    TextMentionTermination,
    MaxMessageTermination
)
from autogen_agentchat.teams import SelectorGroupChat

from autogen_ext.models.openai import OpenAIChatCompletionClient
from autogen_ext.tools.mcp import (
    StdioServerParams,
    mcp_server_tools
)

from config import OPENAI_API_KEY, MODEL_NAME


async def create_team():

    # 1. Connect to OpenAI model
    model_client = OpenAIChatCompletionClient(
        model=MODEL_NAME,
        api_key=OPENAI_API_KEY
    )

    # 2. Connect to MCP server
    server_params = StdioServerParams(
        command=sys.executable,
        args=[os.path.abspath("mcp_server.py")]
    )

    mcp_tools = await mcp_server_tools(server_params)

    # 3. Agent 1 - Customer Support Agent
    customer_support_agent = AssistantAgent(
        name="CustomerSupportAgent",
        model_client=model_client,
        description="Handles greetings and general customer support questions.",
        system_message="""
        You are the Customer Support Agent of AR FASHIONS & GIFTS.

        Welcome customers politely.
        Answer general customer questions.

        For product, price, MOQ and shipping questions,
        hand over to ProductOrderAgent.

        Do not invent business information.
        """
    )

    # 4. Agent 2 - Product and Order Agent
    product_order_agent = AssistantAgent(
        name="ProductOrderAgent",
        model_client=model_client,
        tools=mcp_tools,
        description="Handles product details, prices, MOQ and shipping using MCP tools.",
        system_message="""
        You are the Product and Order Information Agent.

        Use available MCP tools to retrieve:
        - Product details
        - Shipping policy
        - Business information

        Never invent prices, stock or delivery dates.
        Clearly explain when information is unavailable.
        """
    )

    # 5. Agent 3 - Support Manager Agent
    support_manager_agent = AssistantAgent(
        name="SupportManagerAgent",
        model_client=model_client,
        description="Reviews responses and provides the final customer answer.",
        system_message="""
        You are the Support Manager of AR FASHIONS & GIFTS.

        Review the previous agent's response.
        Give a clear, polite and professional final answer.
        Keep your answer simple and customer-friendly.

        Always end your response with the exact word TERMINATE.
        """
    )

    # 6. Termination conditions
    termination = (
        TextMentionTermination("TERMINATE")
        | MaxMessageTermination(6)
    )

    # 7. Selector prompt
    selector_prompt = """
    You are selecting the next agent for AR FASHIONS & GIFTS.

    Available agents:
    {roles}

    Conversation:
    {history}

    Choose only one agent from {participants}.

    Rules:
    - For greetings and general questions, select CustomerSupportAgent.
    - For product, price, MOQ, availability and shipping questions,
      select ProductOrderAgent.
    - After CustomerSupportAgent or ProductOrderAgent responds,
      select SupportManagerAgent.
    - SupportManagerAgent provides the final answer.
    """

    # 8. Selector function
    def selector_func(messages):

        last_speaker = messages[-1].source

        if last_speaker in [
            "CustomerSupportAgent",
            "ProductOrderAgent"
        ]:
            return "SupportManagerAgent"

        return None

    # 9. Create Selector Group Chat
    team = SelectorGroupChat(
        participants=[
            customer_support_agent,
            product_order_agent,
            support_manager_agent
        ],
        model_client=model_client,
        termination_condition=termination,
        selector_prompt=selector_prompt,
        selector_func=selector_func,
        max_turns=6
    )

    # 10. Return the team
    return team
