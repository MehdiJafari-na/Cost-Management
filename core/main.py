from fastapi import FastAPI,HTTPException,status
from typing import Optional



app = FastAPI()

expenses = {} 
next_id = 1

@app.post("/costs",status_code=status.HTTP_201_CREATED)
def create_new_cost(amount:float,description:str):
    global next_id
    create_new_object = {
        "id": next_id,
        "description":description,
        "amount":amount
    }
    expenses[next_id] = create_new_object
    next_id += 1
    return create_new_object

@app.get("/costs",status_code=status.HTTP_200_OK)
def show_all_costs():
    return expenses

@app.get("/costs/{cost_id}",status_code=status.HTTP_200_OK)
def show_cost(cost_id:int):
    for cost in expenses:
        if cost == cost_id: 
            return expenses[cost_id]
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="id not found")

@app.put("/costs/{cost_id}",status_code=status.HTTP_200_OK)
def edit_cost(cost_id:int,amount:Optional[float]=None,description:Optional[str]=None):
    for cost in expenses:
        if cost == cost_id:
            if amount is not None :
                expenses[cost_id]["amount"] = amount
            if description is not None :
                expenses[cost_id]["description"]= description
            return expenses[cost_id]
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="id not found")

@app.delete("/costs/{cost_id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_cost(cost_id:int):
    global next_id
    for cost in expenses:
        if cost == cost_id:
            expenses.pop(cost_id)
            next_id -= 1
            return {"detail":"cost deleted"}
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="id not found")


    
            

