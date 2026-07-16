from pydantic import BaseModel , Field, computed_field , field_validator , model_validator
from typing import Optional
from fastapi import FastAPI
import json

app = FastAPI()

class products(BaseModel):  # class in which basemodel is use is calles pydantic model

    id           : int = Field(...)
    name         : str = Field(..., min_length = 10)
    price        : int = Field(..., gt = 9 , Description = "Price must be greater than zero")
    category     : str = Field(...)
    is_available : bool = Field(...)
    description  : Optional[str] = None

    @field_validator('name')
    @classmethod
    def clean_name(cls, name):
        return name.title()
    
    @field_validator('category')
    @classmethod
    def clean_category(cls, category):
        return category.title()
    
    @model_validator(mode = 'before')
    @classmethod
    def validate_product(cls, values):
        return values
    
obj = products(id = 1, name = "mobile phone", price = 1000, category = "electronics", is_available = True, description = "This is a mobile phone")

# packing of data in jason format

print(obj.model_dump())  # model_dump => Inside of python
print(obj.model_dump_json())  # model_dump_json => Output/Website




