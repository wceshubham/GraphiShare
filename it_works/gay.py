import docker
import json
import os
import shutil
import uuid
import time
from fastapi import FastAPI, UploadFile, File, BackgroundTasks, HTTPException
from fastapi.responses import FileResponse

app = FastAPI()
# --- CONFIGURATION ---
# Ensure these match your actual PC paths
SECURE_TEMP_DIR = r"D:\secure_vault" 
RENDER_OUTPUT = r"D:\secure_vault"

# Job status tracker to prevent the client from downloading partial files
# blender_configuration = {"General_Setting": { "res_x":1920, "res_y":1080, "file_format":"PNG", "samples":128},
#                          "Engine": [
#                                 "CYCLES",
#                                 "BLENDER_EEVEE_NEXT"
#                             ]
#                          }
blender_configuration = {}
job_status = {}

# 1. INITIALIZE DOCKER
try:
    client = docker.from_env()
except Exception as e:
    print(f"CRITICAL ERROR: Docker connection failed: {e}")

# 2. SETUP DIRECTORIES
os.makedirs(SECURE_TEMP_DIR, exist_ok=True)
os.makedirs(RENDER_OUTPUT, exist_ok=True)

# --- WORKER LOGIC ---

def secure_render_worker(job_id: str):
    """
    Handles the render process in the background.
    """
    global job_status
    global blender_configuration


    input_path = os.path.join(SECURE_TEMP_DIR, f"{job_id}.blend")
    blender_configuration = os.path.join(SECURE_TEMP_DIR, f"blender_configuration.json")
    job_status_path = os.path.join(SECURE_TEMP_DIR, f"job_status.json")
    # job_status_path = os.path.join(SECURE_TEMP_DIR, f"job_status.json")
    
    try:
        print(f"[PROCESS] Starting Isolated Render for Job ID: {job_id}")
        
        # This blocks the thread until the container is finished
        client.containers.run(
            image="it-works",
            volumes={
                # job_status_path: {'bind': '/app/input/job_status.json', 'mode': 'ro'},
                job_status_path: {'bind': '/app/job_status.json', 'mode': 'ro'},
                blender_configuration: {'bind': '/app/blender_configuration.json', 'mode': 'ro'},
                input_path: {'bind': '/app/input/file.blend', 'mode': 'ro'},
                RENDER_OUTPUT: {'bind': '/app/output', 'mode': 'rw'}
            },
            device_requests=[
                docker.types.DeviceRequest(count=-1, capabilities=[['gpu']])
            ],
            network_disabled=True,
            detach=False 
        )

        # KEY FIX: Map the internal 'render_result.png' to the external '{job_id}.png'
        # This allows the Manager to find the specific file for the specific user.
        # expected_output = os.path.join(RENDER_OUTPUT, "render_result.png")
        # final_output = os.path.join(RENDER_OUTPUT, f"render_{job_id}.png")

        # if os.path.exists(expected_output):
        #     # Move and rename the file once rendering is 100% complete
        #     os.rename(expected_output, final_output)
        #     job_status[job_id] = "Completed"
        #     print(f"[SUCCESS] Render complete and renamed for {job_id}")
        # else:
        #     print(f"[ERROR] Blender finished but 'render_result.png' was not found.")
        #     job_status[job_id] = "Failed"

    except Exception as e:
        print(f"[ERROR] Docker Execution Failed: {e}")
        # job_status[job_id] = "Error"
        
    # finally:
    #     if os.path.exists(input_path):
    #         os.remove(input_path)
    #         print(f"[SECURITY] Source file shredded.")

# --- API ENDPOINTS ---


@app.post("/upload")
async def upload_secure(background_tasks: BackgroundTasks, file: UploadFile = File(...)):
    global job_status
    global blender_configuration
    if not file.filename.endswith(".blend"):
        raise HTTPException(status_code=400, detail="Only .blend files allowed.")

    job_id = str(uuid.uuid4())

    job_status["job_id"] = job_id
    print(job_status)
    with open('D:\secure_vault\job_status.json', 'w') as f:
    # Parse the file into a Python dictionary or list
        json.dump(job_status, f, indent=4)

    secure_path = os.path.join(SECURE_TEMP_DIR, f"{job_id}.blend")

    try:
        with open(secure_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Upload failed: {e}")

    background_tasks.add_task(secure_render_worker, job_id)
    
    return {
        "status": "Accepted", 
        "job_id": job_id
    }

@app.get("/download/{job_id}")
async def download_result(job_id: str):
    """
    Sends the file only if the job status is 'Completed'.
    """
    global job_status
    global blender_configuration
    file_path = os.path.join(RENDER_OUTPUT, f"render_{job_id}.png")

    # If the job is still rendering, return 404 so the client continues to poll
    # if job_status.get(job_id) != "Completed":
    #     raise HTTPException(status_code=404, detail="Render in progress...")

    # If the status is completed, send the actual file
    if os.path.exists(file_path):
        return FileResponse(
            path=file_path, 
            media_type='image/png', 
            filename=f"render_{job_id}.png"
        )
    
    raise HTTPException(status_code=404, detail="File lost after rendering.")

if __name__ == "__main__":
    import uvicorn
    # 0.0.0.0 is necessary for Ngrok and local network access
    uvicorn.run(app, host="0.0.0.0", port=8000)

