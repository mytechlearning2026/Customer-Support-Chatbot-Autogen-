
import asyncio
import streamlit as st

from agents import create_team
from memory import (
    save_memory,
    get_customer_memory,
    clear_customer_memory
)

st.set_page_config(
    page_title="AR FASHIONS & GIFTS",
    page_icon="🎁",
    layout="centered"
)

st.markdown("""
<style>
.stApp {
    background-color: #fff8fa;
}
h1 {
    color: #a83268;
}
</style>
""", unsafe_allow_html=True)

st.title("🎁 AR FASHIONS & GIFTS")
st.subheader("AI Customer Support Chatbot")

st.write(
    "Welcome! How can we help you today? "
    "Ask us about products, prices, MOQ and shipping."
)

customer_name = st.text_input(
    "Enter your name",
    value="Customer"
).strip()

if not customer_name:
    customer_name = "Customer"

if "messages" not in st.session_state:
    st.session_state.messages = []

if "active_customer" not in st.session_state:
    st.session_state.active_customer = None

if st.session_state.active_customer != customer_name:

    st.session_state.active_customer = customer_name
    st.session_state.messages = []

    previous = get_customer_memory(customer_name)

    for item in previous:
        st.session_state.messages.append({
            "role": item["role"],
            "content": item["message"]
        })

# Sidebar
with st.sidebar:

    st.header("Our AI Team")

    st.write("🤖 Customer Support Agent")
    st.write("📦 Product & Order Agent")
    st.write("👩‍💼 Support Manager Agent")

    st.divider()

    st.write("🔌 MCP Integration: Enabled")
    st.write("🧠 JSON Memory: Enabled")
    st.write("👥 Selector Group Chat: Enabled")

    if st.button("Clear My Chat"):

        clear_customer_memory(customer_name)
        st.session_state.messages = []
        st.rerun()


# Display conversation
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.write(message["content"])


# AI response function
async def get_ai_response(question, customer_name):

    team = await create_team()

    previous_memory = get_customer_memory(customer_name)

    memory_context = ""

    if previous_memory:

        memory_context = "\n".join([
            f'{item["role"]}: {item["message"]}'
            for item in previous_memory[-10:]
        ])

    task = f"""
    Customer name: {customer_name}

    Previous conversation:
    {memory_context}

    New customer question:
    {question}

    You are the AR FASHIONS & GIFTS customer support team.

    Use MCP tools for product, shipping and business information.
    Do not invent prices or availability.
    """

    result = await team.run(task=task)

    # Display agent activity in terminal
    print("\n========== AGENT ACTIVITY ==========")

    for message in result.messages:

        print("\nAgent:", message.source)
        print("Message:", message.content)

    print("\n========== END OF ACTIVITY ==========")

    # Get Support Manager response
    answer = ""

    for message in result.messages:

        if message.source == "SupportManagerAgent":

            content = message.content

            if isinstance(content, str):

                answer = content.replace(
                    "TERMINATE", ""
                ).strip()

    if not answer:

        for message in reversed(result.messages):

            content = getattr(message, "content", "")

            if (
                message.source != "user"
                and isinstance(content, str)
            ):

                answer = content.replace(
                    "TERMINATE", ""
                ).strip()

                break

    return answer or "Sorry, please try again."


# Customer chat input
if question := st.chat_input("Type your question here..."):

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.write(question)

    save_memory(customer_name, "user", question)

    with st.chat_message("assistant"):

        with st.spinner("Our AI team is thinking..."):

            try:

                answer = asyncio.run(
                    get_ai_response(question, customer_name)
                )

                st.write(answer)

                save_memory(
                    customer_name,
                    "assistant",
                    answer
                )

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as error:

                st.error(f"Error: {error}")
