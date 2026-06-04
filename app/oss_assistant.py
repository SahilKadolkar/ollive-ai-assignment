# app/oss_assistant.py

from langchain_ollama import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage

def get_oss_chain():
    llm = OllamaLLM(model="llama3.2")
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a helpful, harmless, and honest AI assistant."),
        MessagesPlaceholder(variable_name="history"),
        ("human", "{input}")
    ])
    
    chain = prompt | llm
    return chain


def chat_oss(chain, history: list, user_input: str) -> tuple:
    response = chain.invoke({
        "history": history,
        "input": user_input
    })
    
    history.append(HumanMessage(content=user_input))
    history.append(AIMessage(content=response))
    
    return response.strip(), history