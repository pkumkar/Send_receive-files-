# receiver.py
# Hand Gesture Based File Receiver

import socket

HOST = "0.0.0.0"
PORT = 5001

s = socket.socket()
s.bind((HOST, PORT))
s.listen(1)

print("📡 Waiting for file...")
conn, addr = s.accept()
print("🔗 Connected from:", addr)

data = b""
while True:
    packet = conn.recv(4096)
    if not packet:
        break
    data += packet

with open("received_file.txt", "wb") as f:
    f.write(data)

conn.close()
s.close()

print("✅ File received & saved successfully")
