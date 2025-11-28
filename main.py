from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from backend.blockchain import Blockchain
from backend.database import employees, attendance_records

app = FastAPI()
blockchain = Blockchain()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class Employee(BaseModel):
    id: str
    name: str

class Attendance(BaseModel):
    employee_id: str
    status: str

@app.post("/add-employee")
def add_employee(emp: Employee):
    employees[emp.id] = emp.name
    return {"message": "Employee added!", "employee": emp}

@app.post("/mark-attendance")
def mark_attendance(att: Attendance):
    record = {"employee_id": att.employee_id, "status": att.status}
    attendance_records.append(record)

    block = blockchain.add_block(record)
    return {
        "message": "Attendance saved in blockchain!",
        "block_index": block.index,
        "block_hash": block.hash
    }

@app.get("/get-chain")
def get_chain():
    return [
        {
            "index": b.index,
            "timestamp": b.timestamp,
            "data": b.data,
            "prev_hash": b.prev_hash,
            "hash": b.hash
        }
        for b in blockchain.get_chain()
    ]

@app.get("/employees")
def get_employees():
    return employees
