# from fastapi import APIRouter
# from app.models.job import Job
# from app.core.db import jobs_collection

# router = APIRouter()

# @router.get("/jobs")
# def get_jobs():
#     jobs = list(jobs_collection.find({}, {"_id": 0}))
#     return jobs

# @router.post("/jobs")
# def add_job(job: Job):
#     jobs_collection.insert_one(job.dict())
#     return {
#         "message": "Job added successfully",
#         "job": job
#     }





from fastapi import APIRouter
from bson import ObjectId
from app.models.job import Job
from app.core.db import jobs_collection

router = APIRouter()

# ➕ CREATE JOB
@router.post("/jobs")
def add_job(job: Job):
    result = jobs_collection.insert_one(job.dict())
    return {
        "message": "Job added successfully",
        "id": str(result.inserted_id)
    }

# 📄 GET ALL JOBS
@router.get("/jobs")
def get_jobs():
    jobs = list(jobs_collection.find())
    for job in jobs:
        job["_id"] = str(job["_id"])
    return jobs

# 🔍 GET SINGLE JOB
@router.get("/jobs/{id}")
def get_job(id: str):
    job = jobs_collection.find_one({"_id": ObjectId(id)})
    if not job:
        return {"error": "Job not found"}

    job["_id"] = str(job["_id"])
    return job

# ✏️ UPDATE JOB
@router.put("/jobs/{id}")
def update_job(id: str, data: dict):
    jobs_collection.update_one(
        {"_id": ObjectId(id)},
        {"$set": data}
    )
    return {"message": "Job updated successfully"}

# ❌ DELETE JOB
@router.delete("/jobs/{id}")
def delete_job(id: str):
    result = jobs_collection.delete_one({"_id": ObjectId(id)})
    return {"message": "Job deleted", "deleted": result.deleted_count}