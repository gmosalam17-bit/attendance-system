import sys
import os
import webbrowser
import threading
import time
import socket

# Add the directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from App import app

def open_browser():
    """Open browser after a short delay"""
    time.sleep(2)
    try:
        webbrowser.open('http://127.0.0.1:5000')
    except Exception as e:
        print(f"Could not open browser automatically: {e}")

def get_local_ip():
    """Get the local machine IP address"""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return "localhost"

if __name__ == "__main__":
    try:
        # Get machine IP
        local_ip = get_local_ip()
        
        # Start browser in separate thread
        threading.Thread(target=open_browser, daemon=True).start()
        
        # Run Flask app
        print("\n" + "="*50)
        print("  ATTENDANCE SYSTEM STARTED")
        print("="*50)
        print(f"\nLocal Access:    http://127.0.0.1:5000")
        print(f"Network Access:  http://{local_ip}:5000")
        print(f"\nDefault PIN: 123456")
        print("\nPress Ctrl+C to stop the server")
        print("="*50 + "\n")
        
        app.run(host='0.0.0.0', port=5000, debug=False, use_reloader=False)
    except KeyboardInterrupt:
        print("\n\nServer stopped by user.")
    except Exception as e:
        print(f"\nError starting server: {e}")
        input("Press Enter to exit...")
