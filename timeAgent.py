

from langchain.tools import Tool
from langchain.agents import load_tools
from langchain.llms import OpenAI

# LLM for built-in tools
llm = OpenAI(temperature=0)

# Load default tools
tools = load_tools(["llm-math"], llm=llm)

# Define your custom tool
def tell_time(_input: str) -> str:
    import datetime
    return datetime.datetime.now().isoformat()

time_tool = Tool(
    name="current_time",
    func=tell_time,
    description="Returns the current server time. Input is ignored."
)

# Add your custom one
tools.append(time_tool)

