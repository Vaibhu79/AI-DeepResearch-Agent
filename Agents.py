# doing the imports of everything which we will need in the application
from langchain.agents import create_agent
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from tools import web_search,scrape_url
from dotenv import load_dotenv
import os

load_dotenv()

#  initilize kar rhe hai hamara model which we will be using for all the work
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature = 0,
    max_tokens = 800,  # Free tier limit: 1000 tokens/min, keeping buffer
    groq_api_key=os.getenv("GROQ_API_KEY")
)

#  now we will be creating the agents which we want and which will be called

# first we will create a search agent 
def build_search_agent():
    return create_agent(
        model=llm,
        tools=[web_search]
    )


# second is our reader and researcher agent

def build_reader_agent():
    return create_agent(
        model=llm,
        tools=[scrape_url]
    )



#  CHAIN 1: WRITER CHAIN
# Step 1: Create prompt template for writer
writer_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are an expert research writer. Write clear, structured and insightful reports."
    ),
    (
        "human",
        """Write a detailed research report on the topic below.

Topic: {topic}

Research Gathered:
{research}

Structure the report as:
- Introduction
- Key Findings (minimum 3 well-explained points)
- Conclusion
- Sources (list all URLs found in the research)

Be detailed, factual and professional."""
    ),
])

writer_chain = writer_prompt | llm | StrOutputParser()



# CHAIN 2: CRITIC CHAIN
# Step 1: Create prompt template for critic
critic_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a sharp and constructive research critic. Be honest and specific."
    ),
    (
        "human",
        """Review the research report below and evaluate it strictly.

Report:
{report}

Respond in this exact format:
Score: X/10
Strengths:
- ...
- ...
Areas to Improve:
- ...
- ...
One line verdict:
..."""
    ),
])

# Step 2: Create the chain (Prompt -> LLM -> Parser)
critic_chain = critic_prompt | llm | StrOutputParser()