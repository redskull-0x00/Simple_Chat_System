import socket
import threading
import os
import shutil


HOST = '127.0.0.1'  #Server's HOST
PORT = 5000         #Server's PORT

# Event flag to signal thread termination
stop_thread = threading.Event()

"""CLIENT"""
def start_client():
    #Clearing the screen
    os.system('cls' if os.name == 'nt' else 'clear')
    #Starting Client
    try:
        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client_socket.connect((HOST, PORT))
        client_socket.settimeout(1.0)

        # Thread for receiving messages
        thread = threading.Thread(target=receive_messages, args=(client_socket,))
        thread.daemon = True #Allow main program to exit even if thread is running
        thread.start()

        #Getting the screen width
        width = shutil.get_terminal_size().columns
        print('-'*width)
        print("Connected to Server .".center(width))
        print('-'*width)
        print("Enter 'info' for server info")
        print("Enter 'exit' or CTRL + C to exit")   
        print('-'*width)

        while True:
            # Display server information when the user types 'info'
            info = f"""
{'-'*width}
|--> Ip Address: {HOST}
|--> Port: {PORT}
|--> A simple chat server ,Type messages and press Enter.Have fun!
{'-'*width}
"""
            #Getting data from client
            message = input("")
            if message.lower() == "exit":
                print("Disconnecting!")
                stop_thread.set()
                break
            if message.lower() == "info":
                print(info)
                continue
            
            #Sending data
            client_socket.send(message.encode())
        #Closing the socket
        client_socket.close()
    except KeyboardInterrupt:
        print("Disconnected!")
    except ConnectionRefusedError:
        print("Couldn't connect , Make sure the server is running!")
    except ConnectionAbortedError:
        print("Disconnected Unexpectedly!")
    except Exception as e :
        print(f"Disconnected Unexpectedly! : {e}")

"""Receiving"""
def receive_messages(client_socket):
    #Receiving messages from server.
    while not stop_thread.is_set():
        try:
            message = client_socket.recv(1024)
            if not message:
                print("\nServer is down!")
                break
            print(message.decode())
        except socket.timeout:
            continue
        except KeyboardInterrupt:
            print("\nDisconnected!")
        except (ConnectionResetError, ConnectionAbortedError):
            print("\nServer closed the connection!")
            os._exit(0)
        except Exception as e:
            if not stop_thread.is_set():
                print(f"\nError: {e}")
            break


if __name__ == "__main__":
    start_client()
