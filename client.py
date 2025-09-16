from langserve import RemoteRunnable
import requests

# Check if server is running
try:
    response = requests.get("http://localhost:8000/")
    print("✅ Server is running!")
except requests.exceptions.ConnectionError:
    print("❌ Server is not running. Please start server.py first!")
    exit(1)

# This points to the API endpoint we just deployed.
remote_chain = RemoteRunnable("http://localhost:8000/chat/")

# We can now use this remote_chain object as if it were the
# original LCEL object, with the same .invoke() and .stream() methods.
# We pass the session_id in the config, just like before.
config = {"configurable": {"session_id": "client_session_123"}}

try:
    # First interaction
    print("Sending first message...")
    response1 = remote_chain.invoke(
        {"question": "Hi! My name is Clara."},
        config=config
    )
    print(f"AI: {response1}")

    # Second interaction (it should remember the name)
    print("\nSending second message...")
    response2 = remote_chain.invoke(
        {"question": "What is my name?"},
        config=config
    )
    print(f"AI: {response2}")

except Exception as e:
    print(f"Error: {e}")
    print("Make sure your server.py is running and accessible at http://localhost:8000")