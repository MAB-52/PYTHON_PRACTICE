from fastapi import FastAPI, HTTPException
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
def sort():
    return