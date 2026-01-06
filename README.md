# SummarizeAI - Deployment Instructions

## Prerequisites

*   Docker
*   Docker Compose

## Deployment Steps

1.  **Clone the repository:**

    ```bash
    git clone <repository_url>
    cd <repository_directory>
    ```

2.  **Create a `.env` file:**

    Create a `.env` file based on the `.env.example` file and fill in the required environment variables.

3.  **Build and run the application using Docker Compose:**

    ```bash
    docker-compose up --build
    ```

4.  **Access the application:**

    The application will be accessible at `http://localhost` (or your server's IP address) on port 80.

## Configuration

*   **Nginx:** The Nginx configuration file (`nginx.conf`) is configured to reverse proxy requests to the application container.  You may need to adjust the `server_name` directive to match your domain.
*   **.env:**  The `.env` file is used to configure environment variables for the application.  Make sure to set the `PORT` variable to the port the application is listening on.