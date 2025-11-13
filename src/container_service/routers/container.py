from typing import List
from fastapi import APIRouter, HTTPException
from ..models import ContainerModel
from .. import database

router = APIRouter()

@router.get("/containers", response_model=List[ContainerModel])
def get_all_containers():
    return database.get_all_containers()

@router.get("/containers/{container_id}", response_model=ContainerModel)
def get_container(container_id: int):
    container = database.get_container_by_id(container_id)
    if not container:
        raise HTTPException(status_code=404, detail="Container not found")
    return container

@router.post("/containers", response_model=ContainerModel, status_code=201)
def create_container(container: ContainerModel):
    return database.create_container(container)

@router.put("/containers/{container_id}", response_model=ContainerModel)
def update_container(container_id: int, container: ContainerModel):
    updated_container = database.update_container(container_id, container)
    if not updated_container:
        raise HTTPException(status_code=404, detail="Container not found")
    return updated_container

@router.delete("/containers/{container_id}", status_code=204)
def delete_container(container_id: int):
    if not database.delete_container(container_id):
        raise HTTPException(status_code=404, detail="Container not found")
    return {"message": "Container deleted successfully"}
