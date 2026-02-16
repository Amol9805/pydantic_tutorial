from pydantic import BaseModel,EmailStr, AnyUrl, Field, field_validator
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

    @field_validator('email')
    @classmethod
    def email_validator(cls, value):
        valid_domains=['hdfc.com', 'icici.com']
        domain_name = value.split('@')[-1]
        
        if domain_name not in valid_domains:
            raise ValueError('not a valid domain')
        return value
    
    @field_validator('name')
    @classmethod
    def transform_name(cls, value):
        return value.upper()

    @field_validator('age', mode='after')# by default after but if used before will run before type coersion error occure if in str
    @classmethod
    def validate_age(cls, value):
        if 0 < value < 100:
            return value
        else:
            raise ValueError("age should be in between 0 and 100")
        
    


def insert_patient_data(patient: Patient):

    print(patient.name)
    print(patient.age)
    print(patient.married)
    print('inserted into database')

def update_patient_data(patient: Patient):

    print(patient.name)
    print(patient.age)
    print(patient.married)
    print('update')

patient_info = {'name':'Swami', 'age': '32','email':'abs_12@hdfc.com', 'linkedin_url':'http://linkedin.com/b123',
                'weight':53.2, 'married':False, 'allergies': ['dust','histamine'], 'contact_details':{'phone':'123456'}}

patient1 = Patient(**patient_info)

insert_patient_data(patient1)
update_patient_data(patient1)