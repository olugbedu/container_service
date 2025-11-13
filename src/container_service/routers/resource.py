from typing import List
from fastapi import APIRouter, HTTPException
from ..models import ResourceModel
from .. import database

router = APIRouter()

@router.get("/resources", response_model=List[ResourceModel])
def get_all_resources():
    return database.get_all_resources()

@router.get("/resources/{resource_id}", response_model=ResourceModel)
def get_resource(resource_id: int):
    resource = database.get_resource_by_id(resource_id)
    if not resource:
        raise HTTPException(status_code=404, detail="Resource not found")
    return resource

@router.post("/resources", response_model=ResourceModel, status_code=201)
def create_resource(resource: ResourceModel):
    return database.create_resource(resource)

@router.put("/resources/{resource_id}", response_model=ResourceModel)
def update_resource(resource_id: int, resource: ResourceModel):
    updated_resource = database.update_resource(resource_id, resource)
    if not updated_resource:
        raise HTTPException(status_code=404, detail="Resource not found")
    return updated_resource

@router.delete("/resources/{resource_id}", status_code=204)
def delete_resource(resource_id: int):
    if not database.delete_resource(resource_id):
        raise HTTPException(status_code=404, detail="Resource not found")
    return {"message": "Resource deleted successfully"}
