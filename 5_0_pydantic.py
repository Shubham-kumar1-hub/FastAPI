from pydantic import BaseModel

class Patient(BaseModel):

    name: str
    age: int

def insert_patient_data(patient : Patient):

    print(patient.name)
    print(patient.age)
    print('inserted into database')

def update_patient_data(patient : Patient):

    print(patient.name)
    print(patient.age)
    print('updated')

patient_info = {'name' : 'Cunha', 'age' : 30}
# patient_info = {'name' : 'Cunha', 'age' : 'thirty'}
patient1= Patient(**patient_info) # Since patient_info is dict, we use ** to open it.

insert_patient_data(patient1)
update_patient_data(patient1)