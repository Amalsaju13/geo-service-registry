# 🌍 Geospatial Service Registry

A high-performance backend system that allows users to register service locations and search for providers based on geographic coverage (radius-based search).

---

## 🚀 Features

* ➕ Create service providers (users) with location & radius
* 📋 List all registered users
* ✏️ Update user details
* ❌ Delete users
* 🔍 Search providers based on geographic coordinates
* 🌐 Integrated frontend UI
* 🐳 Fully Dockerized setup

---

## 🛠 Tech Stack

* **Backend:** Django, Django REST Framework
* **Database:** PostgreSQL
* **Frontend:** HTML, Tailwind CSS, JavaScript
* **Containerization:** Docker, Docker Compose

---

## 📐 Core Logic

The system determines whether a service provider can cover a given location using **distance calculation (Haversine Formula)**.

* Each provider has:

  * Latitude
  * Longitude
  * Service Radius (in KM)
* Search API checks if the distance between coordinates is within the provider’s radius.

---

## ⚙️ Setup Instructions (Fresh System)

### 🔧 Prerequisites

* Install **Docker Desktop**
* Install **Git**

---

### ▶️ Run Project

```bash
git clone https://github.com/YOUR_USERNAME/geo-service-registry.git
cd geo-service-registry

docker-compose up --build
```

---

### 🗄 Run Migrations

```bash
docker-compose exec web python manage.py makemigrations
docker-compose exec web python manage.py migrate
```

---

## 🌐 Access Application

* Backend API:
  http://localhost:8000

* Frontend UI:
  Open:

  ```
  frontend/index.html
  ```

---

## 📡 API Endpoints

| Method | Endpoint             | Description        |
| ------ | -------------------- | ------------------ |
| POST   | `/users`             | Create user        |
| GET    | `/users/all`         | Get all users      |
| PATCH  | `/users/<id>`        | Update user        |
| DELETE | `/users/<id>`        | Delete user        |
| GET    | `/search?lat=&long=` | Search by location |

---

## 🧪 Testing

### 🔹 Thunder Client / Postman

Example:

**Create User**

```json
{
  "name": "Node 1",
  "latitude": 12.9716,
  "longitude": 77.5946,
  "service_radius": 10
}
```

---

### 🔹 UI Testing

* Add user via form
* View users in table
* Search using coordinates

---

## ⚠️ Validations & Edge Cases

* Invalid latitude/longitude handled
* Negative or zero radius rejected
* Non-numeric inputs validated
* Non-existent user update/delete handled
* Empty search returns empty list

---

## 📸 Screenshots

*Add your screenshots here*

* Node Creation
* Search Results
* User List

---

## 🎥 Demo Video

*Add your Sway / Google Drive link here*

---

## 📁 Project Structure

```
geo_service/
│
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
├── wait-for-it.sh
├── manage.py
│
├── geo_service/
├── users/
└── frontend/
```

---

## 💡 Key Highlights

* RESTful API design
* Dockerized environment for easy setup
* Clean separation of backend and frontend
* Scalable and production-ready structure

---

## 🙌 Author

**Amal Saju**

---

## 📬 Submission Notes

* All required features implemented
* UI integrated successfully
* Docker setup included
* API tested using Thunder Client

---
