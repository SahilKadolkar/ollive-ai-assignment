# app/frontier_assistant.py

from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage
from dotenv import load_dotenv

load_dotenv()

def get_frontier_chain():
    llm = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0.7
    )
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a helpful, harmless, and honest AI assistant."),
        MessagesPlaceholder(variable_name="history"),
        ("human", "{input}")
    ])
    
    chain = prompt | llm
    return chain


def chat_frontier(chain, history: list, user_input: str) -> tuple:
    response = chain.invoke({
        "history": history,
        "input": user_input
    })
    
    content = response.content.strip()
    history.append(HumanMessage(content=user_input))
    history.append(AIMessage(content=content))
    
    return content, history