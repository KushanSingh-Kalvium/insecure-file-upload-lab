import requests

print("[*] Starting attack: uploading a malicious file...")

file_path = "/attacker/malicious.exe"

# Create malicious-looking file
with open(file_path, "wb") as f:
    f.write(b"This is malware simulation data.")

files = {
    "file": ("malicious.exe", open(file_path, "rb"), "application/octet-stream")
}

try:
    response = requests.post("http://vuln-app:5000/upload", files=files)
    print("[+] Server Response:", response.text)
except Exception as e:
    print("[-] Attack failed:", e)

print("[*] Attack completed. Check safe-server logs for detection.")
