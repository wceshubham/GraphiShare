import bpy
import sys
from bpy.app.handlers import persistent
import json


# Keep track of the last message to avoid spamming duplicates
last_stats = ""

@persistent
def on_render_stats(stats_string, engine=None):
    global last_stats
    
    # Check if the string has content and is different from the last one
    if stats_string and stats_string != last_stats:

        with open('job_status.json', 'r') as file:
            # Parse the file into a Python dictionary or list
            job_status = json.load(file)

        # We use a [PROGRESS] prefix so the Manager can easily filter these lines later
        print(f"[PROGRESS] {stats_string}")
        job_status["stats_string"] = stats_string
        
        with open('job_status.json', 'w') as file:
            # Parse the file into a Python dictionary or list
            job_status = json.dump(job_status, file)
        # Force the output to be sent immediately (crucial for Docker)
        sys.stdout.flush()
        
        last_stats = stats_string

def attach():
    # Clear existing handlers to prevent double-attaching if the script runs twice
    bpy.app.handlers.render_stats.clear()
    bpy.app.handlers.render_stats.append(on_render_stats)