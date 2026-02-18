import subprocess
import sys

def install():
    try:
        # upgrade pip first just in case
        subprocess.check_call([sys.executable, "-m", "pip", "install", "--upgrade", "pip"])
        
        # install requirements
        result = subprocess.run(
            [sys.executable, "-m", "pip", "install", "-r", "requirements.txt"],
            capture_output=True,
            text=True
        )
        
        with open("install_result.txt", "w") as f:
            f.write("STDOUT:\n")
            f.write(result.stdout)
            f.write("\nSTDERR:\n")
            f.write(result.stderr)
            f.write(f"\nReturn Code: {result.returncode}\n")
            
    except Exception as e:
        with open("install_result.txt", "w") as f:
            f.write(f"EXCEPTION: {e}")

if __name__ == "__main__":
    install()
