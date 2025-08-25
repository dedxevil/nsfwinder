# NSFWinder

NSFWinder is a lightweight Flask-based web service for image moderation, classifying images by their NSFW (Not Safe For Work) likelihood with a percentage score. It leverages the open-source **OpenNSFW2** AI model for fast, local image content moderation.

---

## Features

- Accepts image uploads via REST API
- Returns NSFW probability as a percentage
- Simple Flask app, Dockerized for easy deployment
- Runs locally on port 8888 (configurable)
- No external API keys or internet connection required after initial setup

---

## Technology Stack

- Python 3.10
- Flask web framework
- OpenNSFW2 model for NSFW image detection
- Docker container for simplified deployment

---

## Installation & Setup

### Prerequisites

- Docker installed on your system
- (Optional) Python 3.10+ and pip for local development

### Build and Run with Docker

1. Clone this repository:

    ```
    git clone <your-repo-url>
    cd nsfwinder
    ```

2. Build the Docker image:

    ```
    docker build -t nsfwinder .
    ```

3. Run the container exposing port 8888:

    ```
    docker run -p 8888:8888 nsfwinder
    ```

---

## API Usage

### Endpoint

- **POST** `/moderate`
- **Body**: `multipart/form-data` with key `image` as the image file

### Example using `curl`

