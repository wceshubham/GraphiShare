import time
import gpu_control_class

def background_task():
    while True:
        temp = gpu_control_class.GPUAuditor().get_full_heartbeat()
        print(temp)
        time.sleep(1)
