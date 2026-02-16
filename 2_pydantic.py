from pydantic import BaseModel,EmailStr, AnyUrl, Field
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):

    name: Annotated[str, Field(max_length=50, title='name of patient', description='give name of patient in less than 50 characters', examples=['Amol', 'Swami'])] # constrains plus metadata added using annotated and Field
    email: EmailStr                      #data validation
    linkedin_url:AnyUrl                  #data validation
    age: int = Field(gt=0 , lt=100)   # custom_validation
    weight: Annotated[float ,Field(gt=0, strict = True)]  # strict force to use only float value not str or else
    married: Annotated[Optional[bool], Field(default= None, description='patient mariied or not')]
    allergies:List[str] = Field(max_length=5)# custom_validation
    contact_details: Dict[str, str]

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

patient_info = {'name':'Swami', 'age': '32','email':'abs_12@gmail.com', 'linkedin_url':'http://linkedin.com/b123',
                'weight':53.2, 'married':False, 'allergies': ['dust','histamine'], 'contact_details':{'phone':'123456'}}

patient1 = Patient(**patient_info)

insert_patient_data(patient1)
update_patient_data(patient1)