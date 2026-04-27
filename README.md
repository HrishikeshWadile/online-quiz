# 🚀 Student Feedback Form - DevOps Setup

This project demonstrates a simple **Flask-based Student Feedback Form** integrated with **Docker and Jenkins CI pipeline**.

---

## 📁 Project Structure

```
student-feedback-form/
│── app.py
│── requirements.txt
│── Dockerfile
│── templates/
│     ├── form.html
│     └── responses.html
│── README.md
```

---

# 🔹 1. Run Flask App Locally

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run application

```bash
python app.py
```

### Open in browser

```
http://localhost:5000
```

---

# 🔹 2. Docker Setup

### Build Docker Image

```bash
docker build -t feedback-app .
```

### Run Container

```bash
docker run -d -p 5000:5000 feedback-app
```

### Verify

```
http://localhost:5000
```

---

# 🔹 3. Run Jenkins using Docker

### Pull Jenkins Image

```bash
docker pull jenkins/jenkins:lts
```

---

### Run Jenkins Container (with Docker access)

#### Windows (PowerShell)

```powershell
docker run -d `
  -p 8080:8080 `
  -p 50000:50000 `
  -v /var/run/docker.sock:/var/run/docker.sock `
  -v jenkins_home:/var/jenkins_home `
  --name jenkins-container `
  jenkins/jenkins:lts
```

#### Linux / Mac

```bash
docker run -d \
  -p 8080:8080 \
  -p 50000:50000 \
  -v /var/run/docker.sock:/var/run/docker.sock \
  -v jenkins_home:/var/jenkins_home \
  --name jenkins-container \
  jenkins/jenkins:lts
```

---

### Open Jenkins

```
http://localhost:8080
```

---

### Get Initial Admin Password

```bash
docker exec jenkins-container cat /var/jenkins_home/secrets/initialAdminPassword
```

---

### Setup Jenkins

* Install suggested plugins
* Create admin user

---

# 🔹 4. Jenkins CI Pipeline Setup

## Create Pipeline Job

* Go to **New Item → Pipeline**
* Add GitHub repository URL

---

## Enable Auto Trigger

* Go to **Build Triggers**
* Enable:

```
Poll SCM
* * * * *
```

---

## Add Jenkinsfile

```groovy
pipeline {
    agent any

    stages {
        stage('Clone') {
            steps {
                git 'YOUR_GITHUB_REPO_LINK'
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t feedback-app .'
            }
        }

        stage('Run Container') {
            steps {
                sh 'docker run -d -p 5000:5000 feedback-app'
            }
        }

        stage('Test') {
            steps {
                sh 'curl http://localhost:5000'
            }
        }
    }
}
```

---

# 🔹 5. CI Workflow

```
GitHub → Jenkins → Docker Build → Run Container → Test → Build Status
```

---

# 🔹 6. Test Command

```bash
curl http://localhost:5000
```

---

# ✅ Features Demonstrated

* Flask Web Application
* Docker Containerization
* Jenkins CI Pipeline
* Automated Build & Test
* Poll SCM (Auto Trigger)

---

# 🧠 Notes

* Ensure Docker is running before starting Jenkins
* Port 5000 should be free before running container
* Use `docker ps` to verify running containers

---

# 🎯 Outcome

* Code pushed to GitHub triggers Jenkins build
* Docker image is created automatically
* Application is deployed in container
* Basic test cases are executed
* Build status is displayed in Jenkins

---
