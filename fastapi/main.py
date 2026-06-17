from fastapi import FastAPI , Path , HTTPException , Query
from pydantic import BaseModel , Field , EmailStr , AnyUrl , computed_field  
from typing import Optional , Literal , List , Dict
import json
from fastapi.responses import JSONResponse
app = FastAPI()

class patient(BaseModel):
    id : str = Field(description="id of patient")
    name : str = Field(description="name of patient")
    city : str = Field(description="city of the patient")
    age : int = Field(description="Agge of patient")
    gender : Literal["male","female","others"] = Field(description="Gender of patient")
    height: float = Field(description="Height of patient",gt=0)
    weight : float = Field(description="weight of patient",gt=0)
    @computed_field
    @property
    def bmi(self)-> float:
        return round((self.weight / (self.height / 100) ** 2) , 2)

    @computed_field
    @property
    def verdict_class(self)-> str:
        bmi = self.bmi
        if bmi < 18.5:
            return "Underweight"
        elif bmi < 25:
            return "Normal Weight"
        elif bmi < 30:
            return "Overweight"
        else:
            return "Obese"
 
class patient_updated(BaseModel):
    name : Optional[str] = Field(description="name of patient",default=None)
    city : Optional[str] = Field(description="city of the patient",default=None)
    age : Optional[int] = Field(description="Agge of patient",default=None)
    gender : Optional[Literal["male","female","others"]] = Field(description="Gender of patient",default=None)
    height: Optional[float] = Field(description="Height of patient",default=None)
    weight : Optional[float] = Field(description="weight of patient",default=None)     

def load_data():
    with open("patients.json","r") as file:
        data = json.load(file)
    return data    
def save_data(data):
    with open("patients.json","w") as file:
        json.dump(data , file)
@app.get("/")
def hello():
    return {"message" : "hello world "}

@app.get("/about")
def about():
   return {"message": "This is about"}
@app.get('/view')
def view():
    data = load_data()
    return data
@app.get("/pat/{patient_id}")
def view_pat(patient_id: str = Path(...,description="Enter id of patient ", example="P001")):
    data = load_data()
    if patient_id in data:
        return data[patient_id]
    raise HTTPException(status_code=404 , detail="patient not found")
@app.get("/sort")
def sort_patients(sort_by: str = Query(...,description='sort on the basis of age , weight , height ') , order:str = Query('asc',description="sort in asc or desc")):
    valid_fields = ["age","height","weight","bmi"]
    if sort_by not in valid_fields:
        raise HTTPException(status_code=400 ,detail= f"invalid from {valid_fields}")
    if order not in ['asc','dsc']:
        raise HTTPException(status_code=400, detail=f"select from asc or dsc")
    data = load_data()
    sort_order = True if order=='dsc' else False
    sorted_data = sorted(data.values(), key = lambda x: x.get(sort_by,0) , reverse=sort_order)
    return sorted_data

@app.post('/create')
def mkpat(patient1: patient):
    data = load_data()
    if patient1.id in data:
        raise HTTPException(status_code=400 , detail="patient already exist")
    data[patient1.id]=patient1.model_dump(exclude=['id'])
    save_data(data)
    return JSONResponse(status_code=202 , content="new user created")
@app.put("/update/{patient_id}")
def update_pat(patient_id: str , pat_up : patient_updated):
    data = load_data()
    if patient_id not in data :
        raise HTTPException(status_code=404 , detail="Wrong id ")
    previous = data[patient_id]
    updated = pat_up.model_dump(exclude_unset=True)
    for key,value in updated.items():
        previous[key]= value
    previous["id"] = patient_id
    pdo = patient(**previous)
    previous=pdo.model_dump(exclude=[id])
    data[patient_id] = previous    
    save_data(data)
    return JSONResponse(status_code=202 , content=" user updated")
@app.delete("/del/{patient_id}")
def delete_(patient_id):
    data = load_data()
    if patient_id not in data:
        raise HTTPException(status_code=400,detail="id not found")
    del data[patient_id]
    save_data(data)
    return JSONResponse(status_code=202 ,content= "User deleted")