from fastapi import FastAPI, HTTPException
from database import get_connection
from schemas import ApplyJob,JobCreate,UserCreate,JobUpdate


app=FastAPI()

@app.get("/")
def home():
    return{'message': "Job Portal API Running"}


# Available jobs
@app.get("/jobs")
def get_job():
    conn=get_connection()
    cursor=conn.cursor()

    cursor.execute("SELECT * FROM jobs")
    jobs=cursor.fetchall()
    conn.close()
    return {'jobs':jobs}


# Register user
@app.post("/register")
def register(user:UserCreate):
    conn=get_connection()
    cursor=conn.cursor()

    cursor.execute(
        "INSERT INTO users (name,email) values(?,?)",(user.name,user.email)
    )

    conn.commit()
    conn.close()

    return {'Message':'User Created'}

# New jobs created
@app.post("/create-job")
def create_job(job:JobCreate):
    conn=get_connection()
    cursor=conn.cursor()

    cursor.execute(
        "INSERT INTO jobs(title,company,location,description) values(?,?,?,?)",
        (job.title,job.company,job.location,job.description)
    )

    conn.commit()
    conn.close()

    return{'Message':'Job created'}


# apply jobs
@app.post("/apply")
def apply(data:ApplyJob):
    conn=get_connection()
    cursor=conn.cursor()

    cursor.execute(
        "INSERT INTO applications(user_id,job_id) VALUES (?,?)", (data.user_id, data.job_id)
    )

    conn.commit()
    conn.close()

    return{'Message':'Applied successfully'}



# # get single job
@app.get("/job/{job_id}")
def get_job(job_id:int):
    conn=get_connection()
    cursor=conn.cursor()

    cursor.execute('''SELECT * FROM jobs WHERE id=?''',(job_id,))

    result=cursor.fetchone()
    conn.close()

    if not result:
        raise HTTPException(status_code=404, detail='job not found')

    return dict(result)

# seach any one job
@app.get("/search")
def search_job(title:str="",location:str="",company:str=""):
    conn=get_connection()
    cursor=conn.cursor()

    query="SELECT * FROM jobs WHERE 1=1"
    params=[]

    if title:
        query+= " AND title LIKE ?"
        params.append(f"%{title}%")

    if location:
        query+= " AND location LIKE ?"
        params.append(f"%{location}%")

    if company:
        query += " AND company LIKE ?"
        params.append(f"%{company}%")

    cursor.execute(query,params)

    jobs=cursor.fetchall()
    conn.close()

    if not jobs:
        return {"message": "No jobs found","data":[]}
    

    return [dict(job) for job in jobs]


# jobs Update
@app.put("/job/{job_id}")
def update_job(job_id:int,job:JobUpdate):
    conn=get_connection()
    cursor=conn.cursor()

    cursor.execute('''
    UPDATE jobs 
    SET title=?, company=?, location=?, description=?
    WHERE id=?
''',(job.title,job.company,job.location,job.description,job_id))
    
    conn.commit()
    conn.close()

    return {"Message":"Update job successfully"}


# delete jobs
@app.delete("/delete/{job_id}")
def delete_job(job_id:int):
    conn=get_connection()
    cursor=conn.cursor()

    cursor.execute("DELETE FROM jobs WHERE id =?",(job_id,))

    conn.commit()
    conn.close()
    return {"message":"Job Deleted"}



# limited job check
@app.get("/job-limited")
def get_jobs(limit:int=5,skip:int=0):
    conn=get_connection()
    cursor=conn.cursor()
    print("api hit hoo gai")
    print("Limit",limit,"skip ",skip)

    cursor.execute("SELECT * FROM jobs LIMIT ? OFFSET ?",(limit,skip))
    jobs=cursor.fetchall()
    conn.close()

    return [dict(job) for job in jobs]
