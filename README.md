# FastAPI Hello World

A basic "Hello World" application using FastAPI.

## Setup

1.  Create a virtual environment:
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows use `venv\Scripts\activate`
    ```

2.  Install requirements:
    ```bash
    # using pip-tools
    pip install pip-tools
    pip-compile requirements.in
    pip install -r requirements.txt
    
    # OR directly
    pip install fastapi uvicorn
    ```

## Usage

Run the server:

```bash
uvicorn app.main:app --reload
```

Visit [http://127.0.0.1:8000/](http://127.0.0.1:8000/) to see the output.

Visit [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) for the definitions.
