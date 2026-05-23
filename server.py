import os
import json
import sys
import traceback
import urllib.request
import urllib.error
from http.server import BaseHTTPRequestHandler, HTTPServer

# Simple .env file parser to load environment variables dynamically relative to this script
def load_env():
    # Resolve absolute path relative to server.py directory
    base_dir = os.path.dirname(os.path.abspath(__file__))
    env_paths = [".env", ".env.example"]
    loaded = False
    
    for name in env_paths:
        env_path = os.path.join(base_dir, name)
        if os.path.exists(env_path):
            with open(env_path, "r", encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    # Skip comments and empty lines
                    if not line or line.startswith("#"):
                        continue
                    # Split at the first '='
                    if "=" in line:
                        key, val = line.split("=", 1)
                        key = key.strip()
                        val = val.strip().strip('"').strip("'")
                        # Overwrite in os.environ so changes are loaded dynamically without restarts
                        os.environ[key] = val
            loaded = True
            break

# Load once on startup
load_env()

# Function to call OpenAI API
def call_openai_api(user_input):
    # Reload keys dynamically on request to catch changes without restarting server
    load_env()
    
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        raise ValueError("OPENAI_API_KEY is missing. Please define it in your environment or .env file.")

    # Import prompt content from local prompt_submission module
    try:
        from prompt_submission import PROMPT
    except ImportError:
        raise Exception("Could not find prompt_submission.py. Make sure it is in the same directory.")

    url = "https://api.openai.com/v1/chat/completions"
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {api_key}"
    }

    # Construct chat payload
    payload = {
        "model": "gpt-4o-mini",
        "messages": [
            {"role": "system", "content": PROMPT},
            {"role": "user", "content": user_input}
        ],
        "temperature": 0.2
    }

    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers=headers,
        method="POST"
    )

    try:
        with urllib.request.urlopen(req, timeout=45) as response:
            res_data = json.loads(response.read().decode("utf-8"))
            return res_data["choices"][0]["message"]["content"]
    except urllib.error.HTTPError as e:
        err_body = e.read().decode("utf-8")
        try:
            err_json = json.loads(err_body)
            err_msg = err_json.get("error", {}).get("message", "OpenAI HTTP Error")
        except Exception:
            err_msg = err_body
        raise Exception(f"OpenAI API Error: {err_msg}")
    except Exception as e:
        raise Exception(f"Network error calling OpenAI: {e}")

# HTTP Request Handler to serve static files and proxy audit requests
class ProxyRequestHandler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        # Exception-safe clean logging
        try:
            print(f"[REQUEST] {format % args}")
        except Exception:
            pass

    def do_HEAD(self):
        try:
            # Resolve request path
            path = self.path.split("?")[0]
            clean_path = path.strip("/").lower()
            
            # Map clean paths to support clean URLs and extensions
            path_mapping = {
                "": "index.html",
                "index": "index.html",
                "index.html": "index.html",
                "audit": "audit.html",
                "audit.html": "audit.html",
                "index.css": "index.css",
                "app.js": "app.js"
            }
            
            allowed_files = {
                "index.html": "text/html; charset=utf-8",
                "audit.html": "text/html; charset=utf-8",
                "index.css": "text/css; charset=utf-8",
                "app.js": "application/javascript; charset=utf-8"
            }
            
            if clean_path in path_mapping:
                target_file = path_mapping[clean_path]
                base_dir = os.path.dirname(os.path.abspath(__file__))
                abs_file_path = os.path.join(base_dir, target_file)
                file_size = os.path.getsize(abs_file_path)
                
                self.send_response(200)
                self.send_header("Content-Type", allowed_files[target_file])
                self.send_header("Content-Length", str(file_size))
                self.send_header("Connection", "close")
                self.end_headers()
            else:
                self.send_response(404)
                self.send_header("Content-Type", "text/plain")
                self.send_header("Connection", "close")
                self.end_headers()
        except Exception as e:
            # Log exact exception to a local file for diagnosis
            base_dir = os.path.dirname(os.path.abspath(__file__))
            log_path = os.path.join(base_dir, "server_error.log")
            with open(log_path, "a", encoding="utf-8") as err_file:
                err_file.write(f"\n--- ERROR serving HEAD {self.path} ---\n")
                traceback.print_exc(file=err_file)

    def do_GET(self):
        try:
            # Resolve request path
            path = self.path.split("?")[0]
            clean_path = path.strip("/").lower()
            
            # Map clean paths to support clean URLs and extensions
            path_mapping = {
                "": "index.html",
                "index": "index.html",
                "index.html": "index.html",
                "audit": "audit.html",
                "audit.html": "audit.html",
                "index.css": "index.css",
                "app.js": "app.js"
            }
            
            allowed_files = {
                "index.html": "text/html; charset=utf-8",
                "audit.html": "text/html; charset=utf-8",
                "index.css": "text/css; charset=utf-8",
                "app.js": "application/javascript; charset=utf-8"
            }
            
            if clean_path in path_mapping:
                target_file = path_mapping[clean_path]
                base_dir = os.path.dirname(os.path.abspath(__file__))
                abs_file_path = os.path.join(base_dir, target_file)
                file_size = os.path.getsize(abs_file_path)
                
                self.send_response(200)
                self.send_header("Content-Type", allowed_files[target_file])
                self.send_header("Content-Length", str(file_size))
                self.send_header("Connection", "close")
                self.end_headers()
                
                # Write file bytes to response stream
                with open(abs_file_path, "rb") as f:
                    self.wfile.write(f.read())
            else:
                self.send_response(404)
                self.send_header("Content-Type", "text/plain")
                self.send_header("Connection", "close")
                self.end_headers()
                self.wfile.write(b"404 Not Found")
        except Exception as e:
            # Log exact exception to a local file for diagnosis
            base_dir = os.path.dirname(os.path.abspath(__file__))
            log_path = os.path.join(base_dir, "server_error.log")
            with open(log_path, "a", encoding="utf-8") as err_file:
                err_file.write(f"\n--- ERROR serving GET {self.path} ---\n")
                traceback.print_exc(file=err_file)
            raise e

    def do_POST(self):
        if self.path == "/api/audit":
            # Read content length and parse JSON data
            content_length = int(self.headers.get('Content-Length', 0))
            post_data = self.rfile.read(content_length)

            try:
                payload = json.loads(post_data.decode('utf-8'))
                user_input = payload.get("input", "")

                if not user_input:
                    raise ValueError("Missing 'input' parameter in request body.")

                print(f"[AUDIT] Received audit request. Contacting OpenAI API...")
                report_content = call_openai_api(user_input)
                print(f"[SUCCESS] Audit report generated successfully!")

                # Construct response bytes and length
                response_body = json.dumps({"report": report_content}).encode('utf-8')

                # Send success response
                self.send_response(200)
                self.send_header('Content-Type', 'application/json')
                self.send_header('Content-Length', str(len(response_body)))
                self.send_header('Access-Control-Allow-Origin', '*')
                self.send_header('Connection', 'close')
                self.end_headers()
                
                self.wfile.write(response_body)

            except Exception as e:
                print(f"[ERROR] Audit failed: {e}")
                err_body = json.dumps({"error": str(e)}).encode('utf-8')
                
                self.send_response(500)
                self.send_header('Content-Type', 'application/json')
                self.send_header('Content-Length', str(len(err_body)))
                self.send_header('Access-Control-Allow-Origin', '*')
                self.send_header('Connection', 'close')
                self.end_headers()
                
                self.wfile.write(err_body)
        else:
            self.send_response(404)
            self.send_header("Connection", "close")
            self.end_headers()
            self.wfile.write(b"404 Not Found")

    # Enable CORS for local testing if needed
    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.send_header('Connection', 'close')
        self.end_headers()

def run_server(port=3000):
    server_address = ('', port)
    httpd = HTTPServer(server_address, ProxyRequestHandler)
    print(f"[SERVER] Server started at: http://localhost:{port}")
    print("Press Ctrl+C to stop.")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping server...")
        httpd.server_close()
        sys.exit(0)

if __name__ == "__main__":
    port = 3000
    if len(sys.argv) > 1:
        try:
            port = int(sys.argv[1])
        except ValueError:
            pass
    run_server(port)
