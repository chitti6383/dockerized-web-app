# Dockerized Web Application

A Python Flask web application containerized using Docker
and deployed using Docker Compose.

## Project Overview

This project demonstrates containerization and deployment
of a Python web application using Docker.

## Architecture

Browser
   |
   v
Host Port 5000
   |
   v
Docker Container
   |
   v
Flask Application (Port 5000)

## Technologies Used

- Python 3.12
- Flask
- Docker
- Docker Compose
- Docker Hub
- Git and GitHub

## Project Structure

dockerized-web-app/
├── app.py
├── requirements.txt
├── Dockerfile
├── compose.yaml
├── .dockerignore
└── README.md

## Build Docker Image

docker build -t dockerized-web-app:v1 .

## Run Using Docker

docker run -d -p 5000:5000 \
  --name my-web-app dockerized-web-app:v1

## Run Using Docker Compose

docker compose up -d --build

## Access Application

http://localhost:5000

## Container Management

docker compose ps
docker compose logs
docker compose restart
docker compose down

## Skills Demonstrated

- Docker image creation
- Dockerfile instructions
- Container lifecycle management
- Port mapping
- Docker networking
- Container resource monitoring
- Docker Compose
- Docker Hub image publishing

Jenkins GitHub Webhook Integration Tested Successfully.
