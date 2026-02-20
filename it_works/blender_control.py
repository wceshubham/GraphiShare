import bpy
import os
import blender_monitor
import json

with open('blender_configuration.json', 'r') as file:
    # Parse the file into a Python dictionary or list
    blender_configuration = json.load(file)
with open('job_status.json', 'r') as f:
    # Parse the file into a Python dictionary or list
    job_status = json.load(f)

print(job_status)
class BaseRenderEngine:
    """General settings shared by all engines"""
    def __init__(self, res_x=blender_configuration["General_Setting"]["res_x"], res_y=blender_configuration["General_Setting"]["res_y"], file_format=blender_configuration["General_Setting"]["file_format"], samples=blender_configuration["General_Setting"]["samples"]):
        self.scene = bpy.context.scene 
        self.res_x = res_x
        self.res_y = res_y
        self.file_format = file_format
        self.samples = samples

    def apply_general_settings(self):
        self.scene.render.resolution_x = self.res_x
        self.scene.render.resolution_y = self.res_y
        self.scene.render.image_settings.file_format = self.file_format
        # Set to a single frame for testing
        self.scene.frame_start = 1
        self.scene.frame_end = 1 

class CyclesEngine(BaseRenderEngine):
    def configure(self):
        self.scene.render.engine = 'CYCLES'
        self.scene.cycles.device = 'GPU'
        
        # Access Cycles preferences to enable OptiX/CUDA
        prefs = bpy.context.preferences.addons['cycles'].preferences
        prefs.get_devices()
        prefs.compute_device_type = 'OPTIX' # Use 'CUDA' if the GPU is older than RTX
        
        # Enable all GPU devices found
        for device in prefs.devices:
            if device.type == 'OPTIX' or device.type == 'CUDA':
                device.use = True
                print(f"[SYSTEM] Hardware Found: {device.name}")
            else:
                device.use = False

class EeveeEngine(BaseRenderEngine):
    """Specific settings for the EEVEE (Next) Rasterizer"""
    def configure(self):
        self.scene.render.engine = 'BLENDER_EEVEE_NEXT'
        self.scene.eevee.taa_render_samples = self.samples
        self.scene.eevee.use_raytracing = True 
        self.scene.eevee.shadow_pool_size = '512'

def run_render(blend_path, output_path, engine_type=blender_configuration["Engine"][0]):
    # 1. Load File
    if not os.path.exists(blend_path):
        print(f"[ERROR] .blend file not found at {blend_path}")
        return

    bpy.ops.wm.open_mainfile(filepath=blend_path)
    
    # 2. Attach the monitor
    blender_monitor.attach()

    # 3. Pick and Configure Engine
    if engine_type == "CYCLES":
        renderer = CyclesEngine(res_x=blender_configuration["General_Setting"]["res_x"], res_y=blender_configuration["General_Setting"]["res_y"], samples=256)
        renderer.apply_general_settings()
        renderer.configure()
    else:
        renderer = EeveeEngine(res_x=1280, res_y=720, samples=64)
        renderer.apply_general_settings()
        renderer.configure()

    # 4. Set output and Render
    # In Docker, we save to the 'output' volume
    bpy.context.scene.render.filepath = os.path.join(output_path, f"render_{job_status['job_id']}")
    # bpy.context.scene.render.filepath = os.path.join(output_path, f"render_result")
    
    print("[SYSTEM] Starting Render...")
    bpy.ops.render.render(write_still=True)
    print("[SYSTEM] Render Job Finished.")

if __name__ == "__main__":
    # Internal Docker paths defined in our Dockerfile
    INPUT_FILE = "/app/input/file.blend"
    OUTPUT_DIR = "/app/output"
    # INPUT_FILE = "girl.blend"
    # OUTPUT_DIR = r"C:\Users\HP\Desktop\RenderOutput"
    
    run_render(INPUT_FILE, OUTPUT_DIR, engine_type=blender_configuration["Engine"][0])