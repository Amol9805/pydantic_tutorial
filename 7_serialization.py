from pydantic import BaseModel

class Address(BaseModel):

    city: str
    state: str
    pin:  str

class Patient(BaseModel):

    name: str
    gender: str 
    age: int
    address: Address

address_dict = {'city':'Nashik', 'state':'Maharashtra', 'pin':'422003'}

address1 = Address(**address_dict)

patient_dict = {'name': 'Amol', 'gender': 'male', 'age':'30','address':address1}

patient1 = Patient(**patient_dict)

temp = patient1.model_dump()

print(temp)
print(type(temp))

temp = patient1.model_dump(include=['name'])

print(temp)
print(type(temp))

temp = patient1.model_dump(exclude=['name', 'gender'])

print(temp)
print(type(temp))

temp = patient1.model_dump(exclude={'address':['state']})

print(temp)
print(type(temp))

#exclue_unset = True used neglect values which are not set when exporting