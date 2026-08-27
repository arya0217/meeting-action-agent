from importlib.metadata import version
import langgraph
import langchain_anthropic

print("langgraph:", version("langgraph"))
print("langchain_anthropic:", version("langchain-anthropic"))
print("Imports successful!")