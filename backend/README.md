# EduRisk Analytics Backend API
This is the Lab 08 FastAPI backend for EduRisk Analytics.

# Description
This backend provides basic API endpoints for student records and dashboard summaries.

# Tools
Python
FastAPI
Uvicorn
Swagger UI

# Lab 09 Update: Pydantic Schemas and Validation
In Lab 09, this backend was extended with a validated POST endpoint.

New endpoint:

Method  Endpoint  Description
POST  /risk-check Validate risk-check input and return a risk result
Request Body Example
{
  "student_name": "Sok Dara",
  "course": "Web App",
  "score": 85,
  "attendance": 90,
  "study_hours": 12,
  "notes": "Optional note"
}
Validation Rules
Field Type  Rule
student_name  string  required, not empty
course  string  required, not empty
score integer 0 to 100
attendance  integer 0 to 100
study_hours integer 0 or greater
notes string or null  optional
Risk Rules
High Risk:
score < 60 OR attendance < 70

Medium Risk:
score < 75 OR attendance < 80

Low Risk:
otherwise
Swagger Documentation
http://127.0.0.1:8000/docs
Expected Result
Your README explains the new validated POST endpoint.# EduRisk Analytics Backend API
This is the Lab 08 FastAPI backend for EduRisk Analytics.

# Description
This backend provides basic API endpoints for student records and dashboard summaries.

# Tools
Python
FastAPI
Uvicorn
Swagger UI

# Lab 09 Update: Pydantic Schemas and Validation
In Lab 09, this backend was extended with a validated POST endpoint.

New endpoint:

Method  Endpoint  Description
POST  /risk-check Validate risk-check input and return a risk result
Request Body Example
{
  "student_name": "Sok Dara",
  "course": "Web App",
  "score": 85,
  "attendance": 90,
  "study_hours": 12,
  "notes": "Optional note"
}
Validation Rules
Field Type  Rule
student_name  string  required, not empty
course  string  required, not empty
score integer 0 to 100
attendance  integer 0 to 100
study_hours integer 0 or greater
notes string or null  optional
Risk Rules
High Risk:
score < 60 OR attendance < 70

Medium Risk:
score < 75 OR attendance < 80

Low Risk:
otherwise
Swagger Documentation
http://127.0.0.1:8000/docs
Expected Result
Your README explains the new validated POST endpoint.