# 1st. is "Type validation"

def insert_patient_data(name, age):

    print(name)
    print(age)
    print('inserted into database')

insert_patient_data('amol','thirty')

# 1. one way is to give hint about parameters to be enter (but provided person can see that or wont work)

def insert_patient_data(name: str, age: int):

    print(name)
    print(age)
    print('inserted into database')

insert_patient_data('amol','thirty')

# can solve manually but not for large dataset requirement using if
def insert_patient_data(name: str, age: int):

    if type(name)== str and type(age)== int:
       print(name)
       print(age)
       print('inserted into database')
    else:
        raise TypeError('incorrect data type')

insert_patient_data('amol',90)


#2nd  "Data Validation"

def insert_patient_data(name: str, age: int):

    if type(name)== str and type(age)== int:
       if age < 0:
           print("age cant be negative")
       else:
           print(name)
           print(age)
           print('inserted into database')
    else:
        raise TypeError('incorrect data type')

insert_patient_data('amol',-90)