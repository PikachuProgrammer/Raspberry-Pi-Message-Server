import threading
import socket

setup = False

Commands = ['Prompt:','Broadcast:','Ready:']

#setup

client_socket = socket.create_connection(
    ("10.0.0.172", 9999), 
    source_address=("10.0.0.2", 0)
)

                                         
                                         


client_socket.sendall(b"Hello, Server!\n")

def MessageSender():
    while True:
        message = input("Message: ")
        if message != "":
            client_socket.sendall(f"{message}\n".encode())
            ReceiveMessage()

def CommandHandler(command,message):
    if command == 'Prompt:':
        name = input("")
        client_socket.sendall(f"{name}\n".encode())

    elif command == 'Ready:':
            setup = True
            print("You may now start messaging")
            MessageSender()
    
    elif command == 'Broadcast:':
        print(message)

    

    


def CommandChecker(message):
    
    for command in Commands:

      
        if message.startswith(command):
            
            CommandHandler(command,message)
        

def ReceiveMessage():
        message = client_socket.recv(1024).strip().decode()
       

        if message:
            print(message)
            CommandChecker(message)


while True:
    print("Waiting for server response...")
    ReceiveMessage()


