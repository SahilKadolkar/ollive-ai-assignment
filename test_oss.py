from app.oss_assistant import get_oss_chain, chat_oss

chain = get_oss_chain()
history = []

response1, history = chat_oss(chain, history, "What is the capital of France?")
print("Response 1:", response1)

response2, history = chat_oss(chain, history, "What did I just ask you?")
print("Response 2:", response2)