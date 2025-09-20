# YTX Backend

This is a FastAPI backend application that provides a simple API endpoint returning "Hello World".

## Project Structure

```
ytx-backend
├── src
│   └── app
│       ├── __init__.py
│       ├── main.py
│       ├── api
│       │   └── v1
│       │       └── hello.py
│       └── core
│           └── config.py
├── requirements.txt
├── pyproject.toml
├── Dockerfile
└── README.md
```

## Setup Instructions

1. **Clone the repository**:
   ```
   git clone <repository-url>
   cd ytx-backend
   ```

2. **Install dependencies**:
   If using Poetry:
   ```
   poetry install
   ```

   Or, if using pip:
   ```
   pip install -r requirements.txt
   ```

3. **Run the application**:
   Use the following command to start the FastAPI application:
   ```
   uvicorn src.app.main:app --host 0.0.0.0 --port 8000 --reload
   ```

4. **Access the API**:
   Open your browser and navigate to `http://localhost:8000/api/v1/hello` to see the "Hello World" response.

## Docker

To build and run the application using Docker, use the provided `Dockerfile`. Ensure Docker is installed and running, then execute:
```
docker build -t ytx-backend .
docker run -p 8000:8000 ytx-backend
```

## License

This project is licensed under the MIT License. See the LICENSE file for details.