# Type Valiation & DaTa Validation
from pydantic import BaseModel, EmailStr, AnyUrl, Field
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):

    name: Annotated[str, Field(max_length=50, title='Name of the patient', description='Less than 50 words', examples=['Cunha', 'Bruno'])]
    email : EmailStr  # This is Data Validation
    linkedin_url : AnyUrl # Data Validation
    age: int = Field(gt=0, lt=120)  # This is Range
    weight: Annotated[float, Field(gt=0, strict=True)]  # Strict will not allow str or some other function for weight.
    married: Annotated[bool, Field(default=False)]
    allergies : Optional[List[str]] = None
    contact_details: Dict[str, str]

def insert_patient_data(patient : Patient):

    print(patient.name)
    print(patient.email)
    print(patient.linkedin_url)
    print(patient.age)
    print(patient.weight)
    print(patient.married)
    print(patient.allergies)
    print(patient.contact_details)
    print('inserted into database')

def update_patient_data(patient : Patient):

    print(patient.name)
    print(patient.age)
    print('updated')

# If we write stupid value of email like (abcgmail.com) it will through error -> Data Validation

patient_info = {'name' : 'Cunha', 'email': 'abc@gmail.com','linkedin_url': 'https://www.linkedin.com/in/shubham-kumar-ml-ai/',
                'age' : 30, 'weight': '69.2', 'married': True,
                'contact_details': {'email':'cunha@123.gmail.com', 'phone':'445445'}}
# patient_info = {'name' : 'Cunha', 'age' : 'thirty'}
patient1= Patient(**patient_info) # Since patient_info is dict, we use ** to open it.

insert_patient_data(patient1)
#update_patient_data(patient1)