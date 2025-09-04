from dotenv import load_dotenv
import os
from langchain_core.prompts import PromptTemplate
from langchain.chains import LLMChain
from langchain_openai import ChatOpenAI

from langchain import hub

from langchain_tavily import TavilySearch
from langchain.agents.react.agent import create_react_agent
from langchain.agents import AgentExecutor

load_dotenv()

tools = [TavilySearch()]
llm = ChatOpenAI(temperature=0, model="gpt-4")
react_prompt = hub.pull("hwchase17/react")


agent = create_react_agent(
    llm=llm, 
    tools=tools,
    prompt=react_prompt
    )

agent_executor = AgentExecutor.from_agent_and_tools(agent=agent, tools=tools, verbose=True)
chain = agent_executor


def main():
    print("Hello from langchain-course!")
    # print("Your OpenAPI API Key is:", os.getenv("OPENAPI_API_KEY"))
    response = chain.invoke(
        input={
            "input": "search for 3 job postings for an ai engineer using langchain in the bay area on linkedin and list their details",
        }
    )
    print("Response from chain:", response)

if __name__ == "__main__":
    main()
