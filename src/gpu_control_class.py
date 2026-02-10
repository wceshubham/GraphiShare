import time
import pynvml
import background_threading

class GPUAuditor:
    gpu_audit_data = {}
    
    def __init__(self):
        # We assume the first GPU (index 0)
        self.handle = pynvml.nvmlDeviceGetHandleByIndex(0)
        self.model_name = pynvml.nvmlDeviceGetName(self.handle)

    # 1. THERMAL SENSOR
    def get_thermal_status(self):
        temp = pynvml.nvmlDeviceGetTemperature(self.handle, 0)
        """Returns temperature and a safety boolean."""
        is_safe = temp < 82 # Logic: True if under 82C
        return {"temp": temp, "is_safe": is_safe}

    # 2. VRAM SENSOR (Eligibility Check)
    def get_memory_stats(self):
        """Returns VRAM in MB. Critical for Blender file sizing."""
        info = pynvml.nvmlDeviceGetMemoryInfo(self.handle)
        free_mb = info.free / (1024**2)
        total_mb = info.total / (1024**2)
        return {"free_vram": round(free_mb, 2), "total_vram": total_mb}        

    # 3. UTILIZATION SENSOR (Billing/Busy Check)
    def get_load_stats(self):
        """Returns % of GPU usage."""
        util = pynvml.nvmlDeviceGetUtilizationRates(self.handle)
        usage = util.gpu
        return {"gpu_usage_perent": usage}

    # 4. POWER SENSOR (Electricity Tracking)
    def get_power_draw(self):
        """Returns power in Watts."""            # NVML returns milliwatts
        milliwatts = pynvml.nvmlDeviceGetPowerUsage(self.handle)
        watts = milliwatts / 1000
        return {"power_watts": watts}
    # 5. CLOACK SPEED
    def get_clock_info(self):
        current_clock = pynvml.nvmlDeviceGetClockInfo(self.handle, pynvml.NVML_CLOCK_GRAPHICS)
        # base_clock = pynvml.nvmlDeviceGetClock(self.handle, pynvml.NVML_CLOCK_GRAPHICS, pynvml.NVML_CLOCK_ID_APP_CLOCK_DEFAULT)
        max_clock = pynvml.nvmlDeviceGetMaxClockInfo(self.handle, pynvml.NVML_CLOCK_GRAPHICS)
        return {"current_clock": current_clock, "max_clock": max_clock}

    # THE INTERCONNECTOR: Merges all data into one 'Heartbeat' packet
    def get_full_heartbeat(self):
        thermal = self.get_thermal_status()
        memory = self.get_memory_stats()
        load = self.get_load_stats()
        power = self.get_power_draw()
        clock = self.get_clock_info()

        GPUAuditor.gpu_audit_data = {
            "timestamp": time.time(),
            "model": self.model_name,
            **thermal,
            **memory,
            **load,
            **power,
            **clock
        }
        return GPUAuditor.gpu_audit_data
        # Combine all dictionaries into one

class GPUControl:
    def __init__(self):
        # We assume the first GPU (index 0)
        self.handle = pynvml.nvmlDeviceGetHandleByIndex(0)
        self.model_name = pynvml.nvmlDeviceGetName(self.handle)

    # 1. VRAM SENSOR (Eligibility Check)
    def get_memory_control(self):
        pass

    # 2. CLOACK SPEED
    def get_clock_control(self):
        # pynvml.nvmlDeviceSetPersistenceMode(self.handle, pynvml.NVML_FEATURE_ENABLED)
        pynvml.nvmlDeviceSetGpuLockedClocks(self.handle, 500, 800)
        # print((GPUAuditor.gpu_audit_data["max_clock"])*50/100)

    # THE INTERCONNECTOR: Merges all data into one 'Heartbeat' packet
    def get_full_heartbeat(self):
        thermal = self.get_thermal_status()
        memory = self.get_memory_stats()
        load = self.get_load_stats()
        power = self.get_power_draw()
        clock = self.get_clock_info()

        return {
            "timestamp": time.time(),
            "model": self.model_name,
            **thermal,
            **memory,
            **load,
            **power,
            **clock
        }
        # Combine all dictionaries into one