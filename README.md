# Containerized Flask Demo

A CS2600 final coursework project with one Flask route served on port 8080. It demonstrates packaging a Python HTTP application in a Docker image and testing it through Flask's test client.

## Run with Docker

```sh
docker build -t flask-coursework .
docker run --rm -p 127.0.0.1:8080:8080 flask-coursework
curl http://127.0.0.1:8080/
```

## Test locally

Use Python 3.11 and a virtual environment. Install the dependency with `python -m pip install -r requirements.txt` and run `python -m unittest -v`. The suite checks the home route and the response for an unknown route.

The container runs as a non-root user. It uses Flask's development server for local coursework demonstrations.
