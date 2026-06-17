from pydantic import BaseModel , EmailStr , Field 
from typing import Optional

class student(BaseModel):
    name : str = "nigga" 
    age : Optional[int] = None
    email : EmailStr
    cgpa : float = Field(gt=0 ,lt =10,description="decimal value representing grades")

new_student = {"email": "amiya@gmail.com","cgpa":8}

stud = student(**new_student)
print(stud)    