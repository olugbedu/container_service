class ContainerModel:
    def __init__(self, id, name, status):
        self.id = id
        self.name = name
        self.status = status

    def __repr__(self):
        return f"ContainerModel(id={self.id}, name={self.name}, status={self.status})"

class ResourceModel:
    def __init__(self, resource_id, resource_type, container_id):
        self.resource_id = resource_id
        self.resource_type = resource_type
        self.container_id = container_id

    def __repr__(self):
        return f"ResourceModel(resource_id={self.resource_id}, resource_type={self.resource_type}, container_id={self.container_id})"