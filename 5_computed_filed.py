from pydantic import BaseModel,EmailStr, AnyUrl, Field, field_validator, model_validator, computed_field
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):

    name:str
    email: EmailStr 
    linkedin_url:AnyUrl
    age: int 
    weight: float
    height: float
    married: bool
    allergies:List[str] 
    contact_details: Dict[str, str]


    @computed_field()
    @property
    def bmi(self) -> float:
        bmi = round(self.weight/(self.height**2),2)
        return bmi



def insert_patient_data(patient: Patient):

    print(patient.name)
    print(patient.age)
    print(patient.married)
    print('BMI',patient.bmi)
    print('inserted into database')


patient_info = {'name':'Swami', 'age': '67','email':'abs_12@hdfc.com', 'linkedin_url':'http://linkedin.com/b123',
                'weight':53.2, 'height':1.76, 'married':False, 'allergies': ['dust','histamine'], 'contact_details':{'phone':'123456', 'emergency':'12645'}}

patient1 = Patient(**patient_info)

insert_patient_data(patient1)