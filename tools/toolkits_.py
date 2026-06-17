from langchain_core.tools import tool
@tool
def multiply(a:int , b:int)-> int:
    """multiply two numbers"""
    return a*b
@tool
def add(a:int , b:int)-> int:
    """add two numbers"""
    return a+b
class toolkit:
    def get_tool(self):
        return [add,multiply]
toolkit1= toolkit()
tools = toolkit1.get_tool()

for tool in tools :
    print(tool.name,"=>", tool.description)