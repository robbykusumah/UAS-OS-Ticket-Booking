import threading
import requests
import time

URL = "http://localhost:8000/book"
# SKENARIO 1 (Normal): 10 user, SKENARIO 2 (Tinggi): 200 user
CONCURRENT_USERS = 200 

def send_request():
    while True:
        try:
            requests.post(URL)
        except:
            pass

threads = []
print(f"Memulai Stress Test dengan {CONCURRENT_USERS} user...")
for i in range(CONCURRENT_USERS):
    t = threading.Thread(target=send_request)
    t.start()
    threads.append(t)