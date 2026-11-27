import socketserver
Clients = []

def broadcast_message(Sender,message):
   
    for client in Clients:
        try:
            print(f"Sending message to {client['name']}: {message}")
            client["request"].sendall(f"{Sender['name']}: {message}\n".encode())
        except Exception as e:
            print(f"Error sending message to {client['name']}: {e}")

class MyTCPHandler(socketserver.BaseRequestHandler):
    def handle(self):
        client_adress = self.client_address

        client_data = self.request.recv(1024).strip()
        print (f"Received message from {client_adress}: {client_data.decode()}")
        self.request.sendall(b"Welcome to the server!\n")

    
        self.request.sendall(b"Prompt: Please enter your name: ")

        name = self.request.recv(1024).strip()

        client = {
            "name": name.decode(),
            "address": client_adress,
            "request": self.request
        }
        Clients.append(client)
        self.request.sendall(b"Ready: You may now start sending messages.\n")

        while True:
            try:
                
                message = self.request.recv(1024).strip()
                print(message)
                if not message:
                    break
                broadcast_message(client,message.decode())

            except Exception as e:
                
                
                Clients.remove(client)
                    
                print(f"Error receiving message from {client_adress}: {e}")
                break

while True:
    with socketserver.ThreadingTCPServer(("", 9999), MyTCPHandler) as server:
       
        print("Server started on port 9999")
        server.serve_forever()
