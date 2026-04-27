# Online Quiz Application

A simple web-based quiz application built with Flask.

## Prerequisites

- Python 3.8 or higher
- pip (Python package installer)
- Docker (optional, for containerized deployment)

## Setup

1. Clone the repository or navigate to the project directory.

2. Install the required dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## Running Locally

To run the application locally:

```bash
python app.py
```

The application will start on `http://localhost:5000`.

## Running with Docker

1. Build the Docker image:

   ```bash
   docker build -t online-quiz .
   ```

2. Run the container:

   ```bash
   docker run -p 5000:5000 online-quiz
   ```

   Access the application at `http://localhost:5000`.

## Testing

To run the tests:

```bash
python test_app.py
```

## Project Structure

- `app.py`: Main Flask application
- `requirements.txt`: Python dependencies
- `test_app.py`: Unit tests
- `static/`: Static files (CSS)
- `templates/`: HTML templates
- `Dockerfile`: Docker configuration
- `Jenkinsfile`: CI/CD pipeline configuration