import requests
import time

# 1. Use your Ngrok URL
base_url = "https://hamperedly-complaisant-buena.ngrok-free.dev"
upload_url = f"{base_url}/upload"
file_path = r"C:\Users\Pradnesh Shingrupe\OneDrive\Desktop\girl.blend"

# 2. Upload the file
print(" Uploading to P2P Node...")
with open(file_path, "rb") as f:
    response = requests.post(upload_url, files={"file": f})
    job_id = response.json().get("job_id")
    print(f"✅ Job Accepted! ID: {job_id}")

# 3. Poll for the result
print("⏳ Waiting for render to finish (this may take a minute)...")
download_url = f"{base_url}/download/{job_id}"

while True:
    time.sleep(1) # Wait 10 seconds between checks
    result = requests.get(download_url)
    
    if result.status_code == 200:
        with open(f"render_{job_id}.png", "wb") as f:
            f.write(result.content)
        print(f" SUCCESS! Render saved as render_{job_id}")
        break
    # else:
    #     print("...still rendering...")