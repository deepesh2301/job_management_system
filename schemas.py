from pydantic import BaseModel,Field,EmailStr
from typing import Annotated,Optional

class UserCreate(BaseModel):
    name:Annotated[str, Field( max_length=30, example="Rohit")]
    email:Annotated[EmailStr, Field(example="test@gmail.com")]

class JobCreate(BaseModel):
    title:Annotated[str, Field(example="Frountend Developer")]    
    company:Annotated[str, Field(example="TCS")]
    location:Annotated[str, Field(example="Bhopal")]
    description:Annotated[str, Field(example="React developer required")]

class ApplyJob(BaseModel):
    user_id:Annotated[int, Field(example="1")]
    job_id:Annotated[int, Field(example="1")]


class JobUpdate(BaseModel):
    title:Optional[str]
    company:Optional[str]
    location:Optional[str]
    description:Optional[str]

