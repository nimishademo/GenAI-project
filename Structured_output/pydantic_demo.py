# from pydantic import BaseModel

# class Student(BaseModel):
#     name:str
# new_student ={'name':'nitish'}

# student =Student(**new_student)
# print(type(student))

####default value

# from pydantic import BaseModel

# class Student(BaseModel):
#     name:str ='nitish'
# new_student ={}

# student =Student(**new_student)
# print(type(student))

####optional value


# from pydantic import BaseModel
# from typing import Optional

# class Student(BaseModel):
#     name:str ='nitish'
#     age :Optional[int] = None
# new_student ={'age' '32'}

# student =Student(**new_student)
# print(type(student))