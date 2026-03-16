# Travel Planner API

This is a Django-based API for creating and managing travel projects. It allows users to create projects, add places of interest from the Art Institute of Chicago's collection, and track their status.

## Features

- Create, read, update, and delete travel projects.
- Add places to a project by their Art Institute of Chicago API ID or by a search query.
- Automatic validation to ensure places exist in the Art Institute's collection.
- Limits the number of places per project to 10.
- Prevents adding the same place to a project more than once.

## Setup and Installation

Follow these steps to get the development environment running using Docker.

### Prerequisites

- Docker
- Docker Compose

### Installation and Running

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/KrupkoOleh/Travel-Planner.git
    cd Travel-Planner
    ```

2.  **Build and start the application:**
    ```bash
    docker-compose up --build
    ```

    The API will be available at `http://127.0.0.1:8000/`.

## API Documentation

The API endpoints are documented using OpenAPI (Swagger). Once the server is running, you can access the interactive documentation at:

- **Swagger UI:** [http://127.0.0.1:8000/api/docs/](http://127.0.0.1:8000/api/docs/)

Here you will find all available endpoints, required parameters.
