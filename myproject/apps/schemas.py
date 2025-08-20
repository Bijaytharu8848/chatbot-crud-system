from pydantic import BaseModel



class Blog(BaseModel):
    title : str
    body : str

class Showblog(BaseModel):
    id : int
    title : str
    body : str

    class Config():
        from_attributes = True

class chatrequest(BaseModel):
   
    message : str

# class Showchat(BaseModel):
#     message : str

#     class Config():
#         from_attributes = True