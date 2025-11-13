from pydantic import BaseModel

class ContainerModel(BaseModel):
    id: int
    name: str
    status: str

class ResourceModel(BaseModel):
    resource_id: int
    resource_type: str
    container_id: int
