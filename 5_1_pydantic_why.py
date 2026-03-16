
def insert_patient_data(name, age):

    print(name)
    print(age)
    print('inserted into database')

insert_patient_data('Cunha', 'twenty five')

# Here the problem is we are not floolowing strict schema, since age is not int here instead is a str.
# So, our code is not following type validtaion.

# Solutions : 
def insert_patient_data1(name: str, age:int):

    print(name)
    print(age)
    print('inserted into database')

# insert_patient_data1('Cunha', 30)
insert_patient_data1('Cunha', '30')  # it wont give error. so this is a problem

# Second sol
def insert_patient_data2(name, age):

    if type(name) == str and type(age) == int:
        print(name)
        print(age)
        print('inserted into databse')
    else:
        raise TypeError('Incorrect Data type')
    
insert_patient_data2('Cunha', '30')

# But it is not reliable since it will take up a lot of time while writing big code
# So, we conclude that There is no Type Validation in python. SO we use Pydantic.