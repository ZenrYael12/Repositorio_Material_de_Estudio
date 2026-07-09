# 📚 Repositorio de Material de Estudio UACM

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![Reflex](https://img.shields.io/badge/Reflex-Web_Framework-purple)
![SQLite](https://img.shields.io/badge/SQLite-Database-blue?logo=sqlite)
![Status](https://img.shields.io/badge/Status-Academic_Project-success)

A web application developed with **Python**, **Reflex**, and **SQLite** that allows students of the **Universidad Autónoma de la Ciudad de México (UACM)** to search, upload, and manage academic study materials.

The platform provides different features for students and administrators, making it easier to organize and share educational resources.

---

# Features

## 👨‍🎓 Student Features

* User registration.
* User authentication.
* Search study materials by subject.
* Search study materials by degree program.
* View uploaded study materials.
* Add materials to a favorites list.
* Remove materials from favorites.
* View personal favorites.

## 👨‍🏫 Administrator Features

* Administrator registration.
* Administrator authentication.
* Upload new study materials.
* Approve uploaded materials.
* Remove materials from the repository.

---

# Project Structure

```text
Curso/
│
├── Curso.py
├── DB/
├── components/
├── views/
├── assets/
└── test/
    ├── aceptacion/
    └── unitarias/
```

* **DB/** contains the database logic, business logic, and Reflex states.
* **components/** contains reusable UI components.
* **views/** contains shared interface elements.
* **assets/** stores uploaded files.
* **test/** contains unit and acceptance tests.

---

# Database

The application uses **SQLite** as its database engine.

Main tables include:

* academias
* carreras
* materias
* materiales
* usuarios
* administradores
* listafavoritos

---

# Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
```

Enter the project directory:

```bash
cd YOUR_REPOSITORY
```

Create a virtual environment (optional but recommended):

### Windows

```bash
python -m venv .venv
.venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

If you do not have a requirements file yet:

```bash
pip install reflex
```

---

# Running the Application

Initialize Reflex (only the first time):

```bash
reflex init
```

Run the application:

```bash
reflex run
```

Then open your browser at:

```text
http://localhost:3000
```

---

# Testing

The project includes two testing categories:

```text
test/
├── aceptacion/
└── unitarias/
```

* **Unit Tests** verify the behavior of individual classes and methods.
* **Acceptance Tests** validate the application's functionality from the end-user perspective.

---

# Technologies

* Python
* Reflex
* SQLite
* Git
* GitHub

---

# Screenshots

### Home

![Home](images/Home.png)

### Login (Admin and User)

![Login](images/RecordTypes.png)
![Login](images/LoginAdmin.png)
![Login](images/LoginUser.png)

### Search

![Search](images/SearchMenu.png)
![Search](images/Search1.png)
![Search](images/Search2.png)

### Favorites (Only Users)

![Favorites](images/FavoritesInterface.png)
![Favorites](images/FavoriteMaterialSelected.png)
![Favorites](images/FavoriteMaterialAdd.png)

### Accept and delete Materials (Only Admins)

![Accept and delete Materials](images/AcceptandDelete.png)

### Upload

![Upload](images/Upload.png)

---

# Future Improvements

Some possible enhancements include:

* Password recovery.
* Advanced search filters.
* Cloud storage integration.
* Download statistics.
* Email notifications.
* Material approval workflow.
* Improved administrator dashboard.

---

# Author

**Yael Rodríguez Quiroz**

Software Engineering Student


Developed as an academic project for the **Universidad Autónoma de la Ciudad de México (UACM)**.

---

# License

This project is intended for educational and academic purposes.
