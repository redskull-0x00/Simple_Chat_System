import socket
import threading
import os 
import shutil 

HOST = '127.0.0.1'  # Ip-address
PORT = 5000         # Port

# List to store connected clients
clients = []

#Flag for the server
server_running = True

"""SERVER"""
def start_server():
    #Clearing the screen
    os.system('cls' if os.name=='nt' else 'clear')

    #Starting the server
    global server_running
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
            server.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1) # Allow reuse of the port to avoid "Address already in use" errors
            server.bind((HOST, PORT))
            server.listen()
            server.settimeout(1.0)# Set a 1-second timeout to periodically check server_running flag

            width = shutil.get_terminal_size().columns #Getting the screen width
            print("=" * width)
            print("SERVER ONLINE".center(width))
            print("=" * width)
            print(f"Listening on {HOST}:{PORT}".center(width))
            print("To shutdown the server use CTRL + C".center(width))
            print("-" * width)

            while server_running:
                try:
                    client_socket, addr = server.accept() #Accepting connections
                    clients.append(client_socket) #Adding clients to the list
                    thread = threading.Thread(target=handle_client, args=(client_socket, addr)) #Thread for handling client
                    thread.daemon = True #Allow main program to exit even if thread is running
                    thread.start()
                except socket.timeout:
                    continue

    except KeyboardInterrupt:
        print("-" * width)
        print("Server Shutting Down!".center(width))
        print("-" * width)
        shutdown_server() 
        server_running = False #Setting the flag so the server stops running
    except Exception as e:
        print(f"Error : {e}")
        shutdown_server()

"""HANDLING CLIENTS"""
def handle_client(client_socket, addr):

    # Notify all clients when a new client joins
    client_join = f"[{addr[0]}:{addr[1]}] joined the server."
    print(client_join)
    cj = client_join.encode()
    broadcast(cj,client_socket)

    while True:
        try:
            #Recieving messages
            message = client_socket.recv(1024)
            if not message:
                break

            #Gathering client info
            sender_info = f"[{addr[0]}:{addr[1]}] > "    
            full_message = sender_info.encode() + message
            print(f"[{addr[0]}:{addr[1]}] > {message.decode()}")

            #Sending data to every clients
            broadcast(full_message, client_socket)
        except:
            break

    # Notify all clients when a client disconnects
    client_left = f"[{addr[0]}:{addr[1]}] left the server!"
    print(client_left)
    cl = client_left.encode()
    broadcast(cl,client_socket)

    #Removing client from the list
    if client_socket in clients:
        clients.remove(client_socket)
    #Closing the socket
    client_socket.close()

"""BROADCAST"""
def broadcast(message, sender_socket):
    #Send message to all clients except the sender.
    for client in clients:
        if client != sender_socket:
            try:
                client.send(message)
            except:
                if client in clients:
                    clients.remove(client)

"""SHUTDOWN"""
def shutdown_server():
    #Closing every connection 
    for client in clients:
        try:
            client.close()
        except:
            pass
    #Clearing the list
    clients.clear()
   

if __name__ == "__main__":
    start_server()
