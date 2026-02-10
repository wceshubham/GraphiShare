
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

# if __name__ == "__main__":
#     Permission.require_admin()




