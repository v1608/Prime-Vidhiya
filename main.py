from fastapi import FastAPI, HTTPException, Depends   #creates api , shows 404 401 errors , for jwt verification
from pydantic import BaseModel
from fastapi.security import OAuth2PasswordBearer  # helps fastapi to extract jwt token 
import jwt
import datetime # token expiry time
import sqlite3

app = FastAPI()

SECRET_KEY = "mysecretkey"  # so nobody can change the role manually

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")  # gets token from login api

conn = sqlite3.connect("database.db", check_same_thread=False)
cursor = conn.cursor()

# user table

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE,
    password TEXT,
    role TEXT
)
""")

# courses table 
cursor.execute("""
CREATE TABLE IF NOT EXISTS courses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    course_name TEXT,
    created_by TEXT
)
""")
conn.commit()

class RegisterData(BaseModel):
    username: str
    password: str
    role: str
    
class LoginData(BaseModel):
    username: str
    password: str

class CourseData(BaseModel):
    course_name: str


#  create JWT token 

def create_token(user):
    payload = {               # data stored inside token
        "username": user[1],
        "role": user[3],
        "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=1)    # token expriers within the time stamp and new token will generate 
    }
    token = jwt.encode(payload, SECRET_KEY, algorithm="HS256")   # create secure jwt token
    return token

# verfiy JWT token 
def verify_token(token: str = Depends(oauth2_scheme)):   #automatically gets token from header
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])  # checks if token , secret key are valid and token expired or not ?
        return payload
    except:
        raise HTTPException(status_code=401, detail="Invalid token")   # if token invalid
    

# Register API

@app.post("/register")
def register(data: RegisterData):
    if data.role not in ["teacher", "student"]:  # only roles allowed 
        raise HTTPException(status_code=400, detail="Role must be either 'teacher' or 'student'")
    try:
        cursor.execute("INSERT INTO users (username, password, role) VALUES (?, ?, ?)", (data.username, data.password, data.role))
        conn.commit()
        return {"message": "User registered successfully"}
    except:
        raise HTTPException(status_code=400, detail="Username already exists")
    
# Login API

@app.post("/login")
def login(data: LoginData):

    cursor.execute(
        "SELECT * FROM users WHERE username = ? AND password = ?",   # checks if user exists
        (data.username, data.password)
    )

    user = cursor.fetchone()   # matching user row

    if user is None:
        raise HTTPException(status_code=401, detail="Invalid username or password")

    token = create_token(user)  # creates the jwt for the successful login

    return {
        "access_token": token,  # sends token to postman
        "role": user[3]
    }

# Create Course API
@app.post("/check-user")
def check_user(course: CourseData, user=Depends(verify_token)):
    # teacher create course)
    if user["role"] == "teacher": 
        cursor.execute("INSERT INTO courses (course_name, created_by) VALUES (?, ?)", (course.course_name, user["username"]))
        conn.commit()
        return {
            "message": "Course created successfully",
            "teacher": user["username"],
            "course": course.course_name
        }

    # student view courses
    elif user["role"] == "student":

        cursor.execute(
        "SELECT * FROM courses WHERE course_name = ?",
        (course.course_name,)
    )

    selected_course = cursor.fetchone()   # gets matching course row 

    if selected_course is None:
        raise HTTPException(status_code=404, detail="Course not found")

    return {
        "message": "Course selected successfully",
        "student": user["username"],
        "course": selected_course

    }