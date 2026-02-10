import time
try:
    import pynvml 
    from admin_permission import Permission
    pynvml.nvmlInit()
    HAS_NVIDIA = True
    pynvml.nvmlShutdown()
    Permission.require_admin()

except Exception:
    HAS_NVIDIA = False


if HAS_NVIDIA == True:
    import pynvml
    import gpu_control_class
    import threading
    from background_threading import background_task
    import asyncio
    import time

    pynvml.nvmlInit()
    # background_threading.background_task()
    
    # Create the thread
    my_thread = threading.Thread(target=background_task, daemon=True)
    # # Start the thread
    my_thread.start()
    
    myObject = gpu_control_class.GPUControl()
    def main():
        print("Running...")
        time.sleep(1)
        myObject.get_clock_control()

    if __name__ == "__main__":
        while True:
            main()
            time.sleep(0.5)

    pynvml.nvmlShutdown()
