from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv

load_dotenv()

llm = ChatGroq(
    model_name="llama-3.3-70b-versatile",
    temperature=0.7
)

prompt = ChatPromptTemplate.from_messages([
    ("system", """
    You are an it expert, given a URL of a website, your going to tell if it is a phishing website or a legitimate one."""),
    ("user", "{input}")
])

chain = prompt | llm 

def url_analysis(url: str) -> dict:
    result = chain.invoke({"input": url})
    return result.content


url_analysis(url="http://example.com/login")
