# import threading
# import time

# def background_task():
#     while True:
#         print("Checking GPU...")
#         time.sleep(1)

# # Create the thread
# my_thread = threading.Thread(target=background_task)

# # Start the thread
# my_thread.start()

# # This code runs while the thread is working
# print("Main program is doing other things!")

# # import asyncio

# # print(dir(asyncio))

# import asyncio

# async def brew_coffee():
#     print("Starting coffee...")
#     await asyncio.sleep(2)  # Simulates a slow network or I/O task
#     print("Coffee ready!")
#     return "Espresso"

# async def main():
#     result = await brew_coffee()
#     print(f"Enjoying my {result}")

# # How you start the engine:
# asyncio.run(main())

# import pynvml

# pynvml.nvmlInit()

# handle = pynvml.nvmlDeviceGetHandleByIndex(0)
# mem_clock = pynvml.nvmlDeviceGetSupportedMemoryClocks(handle)[0]
# gpu_clock = pynvml.nvmlDeviceGetSupportedGraphicsClocks(handle, mem_clock)
# print(gpu_clock)

# pynvml.nvmlShutdown()


# import ctypes
# import sys
# import os


# is_admin = ctypes.windll.shell32.ShellExecuteW(
#     None, "runas", sys.executable, " ".join(sys.argv), None, 1
# )

# if is_admin > 32:
#     print("allowed")
# else:
#     print("not allowed")

# def run_as_admin():
#     """
#     Checks if the script is running with Admin rights.
#     If not, it requests elevation and restarts the script.
#     """
#     try:
#         is_admin = ctypes.windll.shell32.IsUserAnAdmin()
#     except:
#         is_admin = False

#     if is_admin == False:
#         print("GraphiShare needs Admin rights to manage GPU thermals...")
#         # Re-run the script with Admin privileges
#         # 'runas' triggers the UAC prompt
#         ctypes.windll.shell32.ShellExecuteW(
#             None, "runas", sys.executable, " ".join(sys.argv), None, 1
#         )
#         sys.exit()

# # CALL THIS FIRST
# run_as_admin()


# import pynvml 
# import time

# time.sleep(1)
# pynvml.nvmlInit()

# handle = pynvml.nvmlDeviceGetHandleByIndex(0)

# def set_gpu_power_safety(handle, reduction_percentage=0.8):
#     try:
#         # 1. Get the default power limit (in milliwatts)
#         # This is the "100%" mark for the laptop
#         default_limit = pynvml.nvmlDeviceGetPowerManagementDefaultLimit(handle)
        
#         # 2. Calculate the safe limit (e.g., 80% of factory default)
#         safe_limit = int(default_limit * reduction_percentage)
        
#         # 3. Apply the limit
#         pynvml.nvmlDeviceSetPowerManagementLimit(handle, safe_limit)
        
#         print(f"✅ Power Limit set to {safe_limit // 1000}W (Reduced to {reduction_percentage*100}%)")
#         input("yes worked:")
#     except pynvml.NVMLError as e:
#         print(f"❌ Could not set power limit: {e}")
#         input("not worked:")

# set_gpu_power_safety(handle)
# print("hello")

# pynvml.nvmlShutdown()

# import subprocess

# class GPUManager:
#     def lock_gpu_clock(self, min_mhz, max_mhz):
#         """Forces the GPU into a specific frequency range."""
#         try:
#             # -lgc stands for Locked Graphics Clocks
#             cmd = f"nvidia-smi -lgc {min_mhz},{max_mhz}"
#             subprocess.run(cmd, shell=True, check=True, capture_output=True)
#             print(f"✅ GPU Locked: {min_mhz}MHz - {max_mhz}MHz")
#         except subprocess.CalledProcessError as e:
#             print(f"❌ Failed to lock clocks: {e.stderr.decode()}")

#     def reset_gpu_clock(self):
#         """Returns control to the auto-boost driver."""
#         try:
#             # -rgc stands for Reset Graphics Clocks
#             subprocess.run("nvidia-smi -rgc", shell=True, check=True, capture_output=True)
#             print("🔄 GPU Clocks returned to factory default.")
#         except subprocess.CalledProcessError as e:
#             print(f"❌ Reset failed: {e.stderr.decode()}")

# # Usage
# gpu = GPUManager()
# gpu.lock_gpu_clock(500, 1000)
# input("test:")





# import subprocess

# def get_gpu_base_clock():
#     try:
#         # We query 'clocks.max.app.graphics' which represents the 
#         # official factory base/standard speed for applications.
#         result = subprocess.run(
#             ["nvidia-smi", "--query-gpu=clocks.default_applications.graphics", "--format=csv,noheader,nounits"],
#             capture_output=True, 
#             text=True, 
#             check=True
#         )
        
#         base_clock = int(result.stdout.strip())
#         return base_clock

#     except subprocess.CalledProcessError:
#         # Fallback: some drivers use different naming. 
#         # Let's try to query current 'graphics' if default_apps is empty.
#         return None
    
# # --- EXECUTION ---
# base_speed = get_gpu_base_clock()

# if base_speed:
#     print(f"📉 Your GPU Base Clock is: {base_speed} MHz")

# else:
#     print("❌ Could not retrieve Base Clock. Trying fallback...")

# import gpu_control_class
# import pynvml
# import threading
# from background_threading import background_task
     
# pynvml.nvmlInit()
# handle = pynvml.nvmlDeviceGetHandleByIndex(0)
# my_thread = threading.Thread(target=background_task, daemon=True)
# # # Start the thread
# my_thread.start()
# obj = gpu_control_class.GPUAuditor()
# temp = gpu_control_class.GPUAuditor().get_full_heartbeat()
# print(temp)
# pynvml.nvmlDeviceSetGpuLockedClocks(handle, 500, 800)

# print((obj.gpu_audit_data["max_clock"])*50/100)
# input("asf")

# pynvml.nvmlShutdown()

import ctypes
import sys
import os

class Permission:
    result_bool : bool = True
    @staticmethod
    def require_admin():
        try:
            is_admin = ctypes.windll.shell32.IsUserAnAdmin()
        except:
            is_admin = False

        if not is_admin:
            # Re-run the script with Admin privileges ('runas')
            # Use 1 to show the window, 0 to hide it
            result = ctypes.windll.shell32.ShellExecuteW(
                None, "runas", sys.executable, " ".join(sys.argv), None, 1
            )
            if result <= 32:
                result_bool = False
            if result > 32:
                result_bool = True
            sys.exit(0)
            os.chdir(os.path.dirname(os.path.abspath(sys.argv[0])))

        # CRITICAL: Admin windows start in C:\Windows\System32. 
        # This moves the process back to your script's folder.
        print(f"cwd : {os.getcwd()}")

        


# --- USAGE ---

if __name__ == "__main__":
    Permission.require_admin()


print("Hello")
    
for _ in range(0,100):
    print("Working....")
    
input("Success. Press Enter to exit...")
