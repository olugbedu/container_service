# Container Service

This project is a standalone container service application designed to facilitate communication with external services and manage data models effectively.

## Project Structure

```
container-service
├── src
│   ├── container_service
│   │   ├── __init__.py
│   │   ├── app.py
│   │   ├── gateway_client.py
│   │   ├── models.py
│   │   ├── router.py
│   │   └── modules
│   │       └── __init__.py
├── tests
│   └── test_router.py
├── Dockerfile
├── requirements.txt
├── CONTAINER_RESOURCE_FLOW.md
└── README.md
```

## Installation

1. Clone the repository:
   ```
   git clone <repository-url>
   cd container-service
   ```

2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

## Usage

To run the container service application, execute the following command:
```
python -m src.container_service.app
```

## Testing

To run the tests, use:
```
pytest tests/test_router.py
```

## Docker

To build the Docker image, run:
```
docker build -t container-service .
```

To run the Docker container, use:
```
docker run -p <host-port>:<container-port> container-service
```

## Documentation

Refer to `CONTAINER_RESOURCE_FLOW.md` for detailed documentation on the resource flow within the container service.