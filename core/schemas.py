from pydantic import BaseModel
from typing import Optional

class BaseCostSchemas(BaseModel):
    pass

class CostCreateSchemas(BaseCostSchemas):
    amount:float
    description:str

class CostUpdateSchemas(BaseCostSchemas):
    amount:Optional[float]=None
    description:Optional[str]=None

class CostResponseSchemas(BaseCostSchemas):
    id : int
    amount:float
    description:str