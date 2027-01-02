from fastapi import FastAPI, HTTPException, Query
import json

app = FastAPI()

def patientsData():
    with open('patients.json', 'r') as f:
        data = json.load(f)
    return data

@app.get("/home")
def hello():
    return {"message" : "THIS IS PATIENT MANAGEMENT SYSTEM"}

@app.get("/view")
def loadPatientsData():
    data = patientsData()
    return data

@app.get("/view/patient/{id}")
def loadPatientDataById(id: str):
    data = patientsData()

    if id in data:
        return data[id]
    raise HTTPException(status_code=404, detail='Patient not found')

@app.get("/sort")
def sort(sortBy:str = Query(...), order:str = Query('asc')):
    valid_fields = ['height', 'bmi', 'weight']

    if sortBy not in valid_fields:
        raise HTTPException(status_code = 400, detail = f"Invalid sort order field select from {valid_fields}")

    if order not in ['asc' , 'desc']:
        raise HTTPException(status_code = 400, detail = 'Invalid order type')

    data = patientsData()

    sort_order = True if order == 'desc' else False

    sort_data = sorted(data.values(), key = lambda x:x.get(sortBy,0), reverse = sort_order)
    return sort_data
    