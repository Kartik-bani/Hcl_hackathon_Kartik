# Hcl_hackathon_Kartik

SmartBank-Modular Banking Backed System

Use case:

User Registration and KYC

- User registration with hashed passwords  
- KYC document upload and storage  
- JWT-based authentication  
- PostgreSQL database using SQLAlchemy ORM 

TechStack

Backend : FastApi
DataBase : PostgreSQL
Auth : JWT
ORM: Pydantic

Users can:

- Register with personal details
- Upload KYC documents
- Get validated and stored securely
- Receive a JWT token for further API access

WorkFlow 

1️ User Registration (POST /users/signup)
Goal: Register a new user.
Flow:
User writes data
FastAPI route validates input with Pydantic (schemas.UserCreate) 
System checks if data already exists based on email.
Password is hashed using passlib (bcrypt).
User data is inserted into the PostgreSQL users table.
JWT token is created and returned in response.

Result:
User created successfully and authenticated immediately.

2️ KYC Upload 
Goal: Attach document proof (PAN, Aadhaar, etc.) to user profile.
Steps:
User sends user_id in URL and file in form-data.
API receives and saves the file to /uploads/ directory.
Path is stored in kyc_document column in the database.
Response confirms upload success.

Result:
KYC document securely stored; linked with user’s profile.

3 DataBase Schema 

Usre table

id
user_id
email
hashed_password

Kyc

id
user_id
document_type
file_path
updated_at

4 frontend templates 

sign_up
login
upload kyc

4 testing and documentation

unit tests/ postman and swagger ui 

Library used
fastapi,uvicorn,sqlalchemy,psycopg2-binary,python-multipart,python-jose,passlib[bcrypt],pydantic

APIs Endpoints

Users

POST
/register
Register User

POST
/login
Login

GET
/users/{user_id}
Get User

KYC

POST
/upload_kyc
Upload Kyc

GET
/kyc/user/{user_id}
List Kyc

GET
/kyc/{kyc_id}
Get Kyc

DELETE
/kyc/{kyc_id}
Delete Kyc

GET
/kyc/download/{kyc_id}
