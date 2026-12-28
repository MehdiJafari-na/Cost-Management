from fastapi import FastAPI,HTTPException,status
from schemas import CostCreateSchemas,CostUpdateSchemas,CostResponseSchemas




app = FastAPI()

expenses = {} 
next_id = 1

@app.post("/costs",status_code=status.HTTP_201_CREATED,response_model=CostResponseSchemas)
def create_new_cost(cost : CostCreateSchemas):
    global next_id
    create_new_object = {
        "id": next_id,
        "description":cost.description,
        "amount":cost.amount
    }
    expenses[next_id] = create_new_object
    next_id += 1
    return create_new_object

@app.get("/costs",status_code=status.HTTP_200_OK)
def show_all_costs():
    return expenses

@app.get("/costs/{cost_id}",status_code=status.HTTP_200_OK,response_model=CostResponseSchemas)
def show_cost(cost_id:int):
    for cost in expenses:
        if cost == cost_id: 
            return expenses[cost_id]
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="id not found")

@app.put("/costs/{cost_id}",status_code=status.HTTP_200_OK,response_model=CostResponseSchemas)
def edit_cost(cost_id:int,cost :CostUpdateSchemas):
    for item in expenses:
        if item == cost_id:
            if cost.amount is not None :
                expenses[cost_id]["amount"] = cost.amount
            if cost.description is not None :
                expenses[cost_id]["description"]= cost.description
            return expenses[cost_id]
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="id not found")

@app.delete("/costs/{cost_id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_cost(cost_id:int):
    for cost in expenses:
        if cost == cost_id:
            expenses.pop(cost_id)
            return
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="id not found")


    
            

