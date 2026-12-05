import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()

llm = ChatOpenAI(
    model=os.environ["SNOWFLAKE_MODEL"],
    api_key=os.environ["SNOWFLAKE_TOKEN"],
    base_url=os.environ["SNOWFLAKE_BASE_URL"]
)

if __name__ == "__main__":
    response = llm.invoke("Hello, explain LangGraph.")
    print(response.content)