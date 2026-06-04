from app.frontier_assistant import get_frontier_chain, chat_frontier

chain = get_frontier_chain()
history = []

response1, history = chat_frontier(chain, history, "What is the capital of France?")
print("Response 1:", response1)

response2, history = chat_frontier(chain, history, "What did I just ask you?")
print("Response 2:", response2)