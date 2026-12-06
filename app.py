
import streamlit as st
from services.ai_service import classify_question

from services.leave_service import (
    get_leave_balance,
    get_leave_history
)

# Page configuration
st.set_page_config(
    page_title="Company HR Assistant",
    page_icon="🤖"
)

# Chatbot heading
st.title("🤖 Company HR Assistant")

st.caption("Ask questions about your leave balance and leave history.")

# Temporary employee ID for demonstration
employee_id = 101


# Function to process employee questions

def get_chatbot_response(question):

    # Ask OpenAI to identify the question's intent
    intent = classify_question(question)

    # Leave balance
    if intent == "LEAVE_BALANCE":

        balances = get_leave_balance(employee_id)

        if not balances:
            return "No leave balance records found."

        response = "Here is your leave balance:\n\n"

        for balance in balances:
            response += (
                f"- {balance['leave_type']}: "
                f"{balance['remaining_days']} days remaining\n"
            )

        return response

    # Leave history
    elif intent == "LEAVE_HISTORY":

        history = get_leave_history(employee_id)

        if not history:
            return "You don't have any leave requests."

        response = "Here are your leave requests:\n\n"

        for request in history:
            response += (
                f"- {request['leave_type']}\n"
                f"  From: {request['from_date']}\n"
                f"  To: {request['to_date']}\n"
                f"  Status: {request['status']}\n\n"
            )

        return response

    # Other questions
    else:
        return (
            "I can help you with leave balances "
            "and previous leave requests. "
            "Please ask me an HR-related question."
        )

# Streamlit input box for employee questions

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "Hello! How can I help you today?"
        }
    ]

# Display chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input box
if prompt := st.chat_input("Ask your HR question..."):

    # Display employee question
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    # Get AI response
    response = get_chatbot_response(prompt)

    # Display assistant response
    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })

    with st.chat_message("assistant"):
        st.markdown(response)
