from pydantic import BaseModel, EmailStr


class ContactBase(BaseModel):
    name:str
    email:EmailStr
    message:str

class UpdateBase(BaseModel):
    name:str
    email:EmailStr
    message:str

class DeleteBase(BaseModel):
    contact_id:str

class Read_contactBase(BaseModel):
    page:int
    rec_size:int

