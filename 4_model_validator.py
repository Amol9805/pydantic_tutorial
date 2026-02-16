from pydantic import BaseModel,EmailStr, AnyUrl, Field, field_validator, model_validator
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):

    name:str
    email: EmailStr 
    linkedin_url:AnyUrl
    age: int 
    weight: float
    married: bool
    allergies:List[str] 
    contact_details: Dict[str, str]


    @model_validator(mode='after')
    @classmethod
    def validate_emergency_contact(cls, model):
        if model.age > 60 and 'emergency' not in model.contact_details:
            raise ValueError('patients older than 60 must have an emergency contact number')
        else:
            return model



def insert_patient_data(patient: Patient):

    print(patient.name)
    print(patient.age)
    print(patient.married)
    print('inserted into database')


patient_info = {'name':'Swami', 'age': '67','email':'abs_12@hdfc.com', 'linkedin_url':'http://linkedin.com/b123',
                'weight':53.2, 'married':False, 'allergies': ['dust','histamine'], 'contact_details':{'phone':'123456', 'emergency':'12645'}}

patient1 = Patient(**patient_info)

insert_patient_data(patient1)
