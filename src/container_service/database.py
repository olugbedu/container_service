from typing import List, Dict
from .models import ContainerModel, ResourceModel

db: Dict[str, List] = {
    "containers": [],
    "resources": []
}

def get_all_containers() -> List[ContainerModel]:
    return db["containers"]

def get_container_by_id(container_id: int) -> ContainerModel:
    for container in db["containers"]:
        if container.id == container_id:
            return container
    return None

def create_container(container: ContainerModel) -> ContainerModel:
    db["containers"].append(container)
    return container

def update_container(container_id: int, container_update: ContainerModel) -> ContainerModel:
    for i, container in enumerate(db["containers"]):
        if container.id == container_id:
            db["containers"][i] = container_update
            return container_update
    return None

def delete_container(container_id: int) -> bool:
    for i, container in enumerate(db["containers"]):
        if container.id == container_id:
            del db["containers"][i]
            return True
    return False

def get_all_resources() -> List[ResourceModel]:
    return db["resources"]

def get_resource_by_id(resource_id: int) -> ResourceModel:
    for resource in db["resources"]:
        if resource.resource_id == resource_id:
            return resource
    return None

def create_resource(resource: ResourceModel) -> ResourceModel:
    db["resources"].append(resource)
    return resource

def update_resource(resource_id: int, resource_update: ResourceModel) -> ResourceModel:
    for i, resource in enumerate(db["resources"]):
        if resource.resource_id == resource_id:
            db["resources"][i] = resource_update
            return resource_update
    return None

def delete_resource(resource_id: int) -> bool:
    for i, resource in enumerate(db["resources"]):
        if resource.resource_id == resource_id:
            del db["resources"][i]
            return True
    return False
