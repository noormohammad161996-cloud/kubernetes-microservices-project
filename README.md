# 🚀 Kubernetes Microservices Project (Frontend + Backend)

## 📌 Overview

This project demonstrates a **microservices architecture** deployed on Kubernetes using:

* 🐍 Python Flask (Backend API)
* 🌐 Nginx (Frontend UI)
* 🐳 Docker (Containerization)
* ☸️ Kubernetes (Deployment & Orchestration)
* 🧪 Minikube (Local Kubernetes cluster)

---

## 🧱 Architecture

```
Frontend (Nginx) ---> Backend (Flask API)
         |
         v
   Kubernetes Service
         |
         v
       Pods
```

---

## 📁 Project Structure

```
Kubernetes-project/
│
├── backend/
│   ├── app.py
│   ├── requirements.txt
│   └── Dockerfile
│
├── frontend/
│   ├── index.html
│   └── Dockerfile
│
└── k8s/
    ├── backend-deployment.yaml
    ├── backend-service.yaml
    ├── frontend-deployment.yaml
    └── frontend-service.yaml
```

---

## ⚙️ Prerequisites

* Docker installed
* Minikube installed
* kubectl installed

---

## 🚀 Setup & Run

### 1️⃣ Start Minikube

```
minikube start --memory=2048 --cpus=2
```

---

### 2️⃣ Use Minikube Docker

```
eval $(minikube docker-env)
```

---

### 3️⃣ Build Docker Images

```
docker build -t backend-app ./backend
docker build -t frontend-app ./frontend
```

---

### 4️⃣ Deploy to Kubernetes

```
kubectl apply -f k8s/
```

---

### 5️⃣ Verify

```
kubectl get pods
kubectl get svc
```

---

### 6️⃣ Access Application

```
minikube service frontend-service
```

---

## 🔍 Features

* ✅ Multi-service architecture
* ✅ Frontend to backend communication
* ✅ Kubernetes Deployments & Services
* ✅ Debugging real-world issues (CORS, networking)
* ✅ Scalable architecture (replicas)

---

## 🧠 Key Learnings

* Difference between **ClusterIP vs NodePort**
* Kubernetes internal DNS vs external access
* Debugging service connectivity issues
* Docker image building inside Minikube
* Microservices communication

---

## 🐞 Issues Faced & Solutions

### ❌ Backend not reachable

✔ Fixed by exposing backend using NodePort

### ❌ CORS error

✔ Fixed using Flask-CORS

### ❌ Service not accessible

✔ Used `minikube service` for tunneling

### ❌ Browser not opening (WSL)

✔ Opened URL manually

---

## 🎯 Future Improvements

* 🔹 Add Ingress (custom domain routing)
* 🔹 Add Database (MongoDB/PostgreSQL)
* 🔹 CI/CD pipeline (GitHub Actions)
* 🔹 Deploy on cloud (AWS EKS)

---

## 👨‍💻 Author

**Noor Mohammad**

GitHub: https://github.com/noormohammad161996-cloud

---

## ⭐ If you like this project

Give it a ⭐ on GitHub!
