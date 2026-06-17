from langchain_core.tools import StructuredTool
from pydantic import BaseModel , Field

class multiply(BaseModel):
    a: int = Field(description="The first number ")
    b: int = Field(description="The second number")

def multiply_func(a:int , b:int)-> int:
    return a*b
multiply_tool = StructuredTool.from_function(
    func=multiply_func,
    name="multiply",
    description="This multiplies two numbers",
    args_schema=multiply
)
result = multiply_tool.invoke({
    "a":3,
    "b":4
})
print(result)