import streamlit as st
import boto3
import json
import time
import uuid

# ---------------------------
# AWS Client
# ---------------------------
client = boto3.client("bedrock-agentcore", region_name="ap-south-1")

AGENT_RUNTIME_ARN = "arn:aws:bedrock-agentcore:ap-south-1:179822996285:runtime/ifsc_agent-JoqqjG51KI"

# Streamlit page config
st.set_page_config(page_title="IFSC Finder Agent", page_icon="🏦", layout="wide")

st.title("🏦 IFSC Finder – Bedrock AgentCore Demo")
st.write("Ask anything like: *'Tell me about IFSC UCBA0000184'* or *'What is HDFC0001234?'*")

# Session state for chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# ---------------------------
# Function: Stream AgentCore Response
# ---------------------------
def stream_agentcore_response(prompt: str):
    """Send prompt to AgentCore and stream the response token-by-token."""
    
    runtime_session_id = str(uuid.uuid4()).replace("-", "") + "xyz123"  # 33+ chars
    payload = json.dumps({"prompt": prompt})

    # Show spinner while waiting for AgentCore to respond
    with st.spinner("🤖 AgentCore is thinking..."):
        response = client.invoke_agent_runtime(
            agentRuntimeArn=AGENT_RUNTIME_ARN,
            runtimeSessionId=runtime_session_id,
            payload=payload,
            qualifier="DEFAULT",
        )
        raw = response["response"].read()
        data = json.loads(raw)

    # Extract text from agent response
    text = ""
    try:
        blocks = data.get("result", {}).get("content", [])
        if blocks:
            text = blocks[0].get("text", "")
    except Exception:
        text = str(data)

    # Simulated streaming in Streamlit
    placeholder = st.empty()
    streamed = ""

    for ch in text:
        streamed += ch
        placeholder.markdown(streamed)
        time.sleep(0.015)

    return streamed


# ---------------------------
# Chat UI
# ---------------------------
# Show conversation history
for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.chat_message("user").markdown(msg["content"])
    else:
        st.chat_message("assistant").markdown(msg["content"])

# Input box
user_prompt = st.chat_input("Ask your IFSC / bank question...")

if user_prompt:
    # Show user message
    st.chat_message("user").markdown(user_prompt)
    st.session_state.messages.append({"role": "user", "content": user_prompt})

    # AI response
    with st.chat_message("assistant"):
        streamed_text = stream_agentcore_response(user_prompt)

    # Save response
    st.session_state.messages.append({"role": "assistant", "content": streamed_text})
