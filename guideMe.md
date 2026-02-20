
# 🎓 Student Management System - Deployment Guide

Welcome to your Cloud Application Development project! This guide will walk you through setting up, containerizing, and deploying your application.

## 1. Project Setup
- Ensure you have **Python 3.9+** and **Docker Desktop** installed.
- Save all the files provided in this XML (main.py, index.html, Dockerfile, requirements.txt) into a folder named `student-management`.

## 2. Local Testing
Run the following commands in your terminal:
```bash
# Install dependencies
pip install -r requirements.txt

# Start the server
python main.py
```
Open `http://localhost:8080` in your browser. Verify you can Add, View, and Delete students.

## 3. Dockerizing the Application
Use your Docker Hub username and index number as required by the assignment.

```bash
# Replace <username> and <index-no> with your actual details
export DOCKER_IMAGE="<username>/your-index-no:v1"

# Build the image
docker build -t $DOCKER_IMAGE .

# Test the container locally
docker run -p 8080:8080 $DOCKER_IMAGE
```

## 4. Pushing to Docker Hub
```bash
# Login (Enter password when prompted)
docker login

# Push the image
docker push $DOCKER_IMAGE
```

## 5. Deploying to Google Cloud Run
1. Go to [Google Cloud Console](https://console.cloud.google.com/).
2. Select **Cloud Run** and click **Create Service**.
3. Choose **Deploy one revision from an existing container image**.
4. Enter your Docker Hub image path: `docker.io/<username>/your-index-no:v1`.
5. Set **Service name** (e.g., student-system).
6. Under **Authentication**, select **Allow unauthenticated invocations**.
7. Under **Container(s), Volumes, Networking**, ensure the container port is set to **8080**.
8. Click **Create**.

## 6. API Verification (Postman)
To verify your API, import these endpoints into Postman:

- **GET All Students:** `GET [YOUR_URL]/api/students`
- **POST New Student:** `POST [YOUR_URL]/api/students`
  - Body (JSON): `{"name": "Alice", "age": 21, "grade": "A", "email": "alice@uni.com"}`
- **PUT Update Student:** `PUT [YOUR_URL]/api/students/1`
  - Body (JSON): `{"name": "John Updated", "age": 21, "grade": "A+", "email": "john@uni.com"}`
- **DELETE Student:** `DELETE [YOUR_URL]/api/students/1`

## 7. Submission Checklist
- [ ] Take a screenshot of your **Docker Hub** repository showing the image.
- [ ] Take a screenshot of the **Cloud Run** dashboard showing "Status: Green/Healthy".
- [ ] Take a screenshot of the **Website** running on the Cloud Run `.a.run.app` URL.
- [ ] Take a screenshot of your **Terminal** during the `docker build` process.
- [ ] Compile the report using the structure provided in the assignment PDF.
