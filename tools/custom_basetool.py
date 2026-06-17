from langchain_core.tools import BaseTool
from typing import Type
from pydantic import BaseModel , Field

class multiply(BaseModel):
    a: int = Field(description="The first number ")
    b: int = Field(description="The second number")

class multiply_tool(BaseTool):
    name : str = "multiply"
    description : str = "multiply two numbers"
    args_schema : Type[BaseModel] = multiply     

    def _run(self, a: int, b:int) -> int:
        return a*b
    
tool = multiply_tool()
result = tool.invoke({
    'a':2,
    'b':3
})
print(result)
