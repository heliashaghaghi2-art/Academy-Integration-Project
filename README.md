# Academy Integration Project

## 1. Project Overview

This project demonstrates the integration of Microsoft SQL Server, Python, Flask, and n8n.

The main purpose is to retrieve student data from a SQL Server database, process the information using Python, and create student performance reports through n8n workflows.

## 2. Technologies Used

- Microsoft SQL Server
- Python 3
- Flask
- pyodbc
- n8n
- JavaScript

## 3. Database Information

**Database Name:** `ProjectAcademyLab`

**Main Tables:**
- `Students`
- `Enrollments`

The database contains student information, course enrollment records, and student scores.

## 4. Python Application

The Python application uses Flask to provide REST API endpoints.

### API Endpoints

| Endpoint | Method | Description |
|---|---|---|
| `/` | GET | Checks API availability |
| `/students` | GET | Retrieves all students |
| `/student-averages` | GET | Retrieves student enrollment counts and average scores |

### Running the Application

Install the required packages:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python app.py
```

The API will be available at:

`http://127.0.0.1:5000`

## 5. n8n Workflows

The project includes workflows for:

1. Retrieving student information directly from SQL Server.
2. Generating student average score reports.
3. Analyzing course