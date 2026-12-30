from pydantic import BaseModel,Field
from typing import Optional

class BaseCostSchemas(BaseModel):
    amount:float = Field(gt=0)
    description:str = Field(min_length=1)

class CostCreateSchemas(BaseCostSchemas):
    pass

class CostUpdateSchemas(BaseModel):
    amount: Optional[float] = Field(default=None, gt=0)
    description: Optional[str] = Field(default=None, min_length=1)

class CostResponseSchemas(BaseCostSchemas):
    id : int 
    