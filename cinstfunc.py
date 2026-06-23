import subprocess
import os

def get_http_status(url):
    """Performs a quick HEAD request to get the true HTTP status code."""
    cmd = ["curl", "-sSIL", url]
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        return "ERROR"
    
    lines = result.stdout.splitlines()
    if not lines:
        return "ERROR"
        
    parts = lines[0].split()
    return parts[1] if len(parts) >= 2 else "ERROR"

def install(filename):
    f = filename.strip().split("/")
    print(f"[*] Processing layout: {f}")
    
    if len(f) < 3:
        print(f"[!] Error: Invalid format '{filename}'.")
        return

    author = f[0]
    repo = f[1]
    local_filename = f[-1]
    
    # ---------------------------------------------------------
    # STRATEGY 1: Smart Defaults (Assume no branch is specified)
    # everything after 'repo' is treated as the remote file path
    # ---------------------------------------------------------
    default_path = "/".join(f[2:])
    
    # Test 'main'
    url_main = f"https://raw.githubusercontent.com/{author}/{repo}/main/{default_path}"
    if get_http_status(url_main) == "200":
        print(f"[+] Found on 'main' branch. Downloading...")
        subprocess.run(["curl", "-sSL", url_main, "-o", local_filename])
        return

    # Test 'master'
    url_master = f"https://raw.githubusercontent.com/{author}/{repo}/master/{default_path}"
    if get_http_status(url_master) == "200":
        print(f"[+] Found on 'master' branch. Downloading...")
        subprocess.run(["curl", "-sSL", url_master, "-o", local_filename])
        return

    # ---------------------------------------------------------
    # STRATEGY 2: Explicit Custom Branch Override
    # If len >= 4 and default branches failed, the 3rd element 
    # must be an explicit branch name (e.g., dev, feature, v1.0)
    # ---------------------------------------------------------
    if len(f) >= 4:
        custom_branch = f[2]
        custom_path = "/".join(f[3:])
        url_custom = f"https://raw.githubusercontent.com/{author}/{repo}/{custom_branch}/{custom_path}"
        
        if get_http_status(url_custom) == "200":
            print(f"[+] Found on custom branch '{custom_branch}'. Downloading...")
            subprocess.run(["curl", "-sSL", url_custom, "-o", local_filename])
            return

    print(f"[-] Error: Could not find file specified by '{filename}' on main, master, or custom branch.")