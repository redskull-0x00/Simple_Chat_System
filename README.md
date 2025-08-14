# Simple Chat System

Simple Chat System is a lightweight chat system built using Python sockets. It allows multiple clients to connect to a server and exchange messages in real-time over a local network (LAN) or localhost. This project is ideal for learning about socket programming, threading, and basic networked applications.

## Features
- Multi-client support: Multiple users can join and chat simultaneously.
- Real-time messaging: Messages are broadcast to all connected clients except the sender.
- Simple commands: Type 'info' in the client for server details, or 'exit' to disconnect.
- Graceful shutdown: Server can be stopped with Ctrl+C, closing all connections.
- Cross-platform: Works on Windows, Linux, and macOS (with minor terminal differences).

## Requirements
- Python 3.x (tested on Python 3.12)
- No external libraries required (uses built-in modules: socket, threading, os, shutil).

## Installation
1. Clone the repository (or download the files):
   ```
   git clone https://github.com/redskull-0x00/Simple_Chat_System.git
   cd Simple_Chat_System
   ```

2. Ensure you have the two main files:
   - `server.py`: Runs the chat server.
   - `client.py`: Runs the chat client (can be run on multiple machines/devices).

## Configuration
### Setting the IP Address
The default `HOST` in both scripts is set to `'127.0.0.1'` (localhost), which works for testing on a single machine. For chatting over a local network (LAN), you need to update the `HOST` variable in both `server.py` and `client.py` to the server's local IP address. This avoids confusion and ensures clients can connect properly.

#### How to Find Your Server's IP Address:
- **Windows**:
  1. Open Command Prompt (cmd.exe).
  2. Run: `ipconfig`.
  3. Look under "Ethernet adapter" or "Wireless LAN adapter" for the "IPv4 Address" (e.g., 192.168.1.100). Use this as `HOST` in both scripts.
  
- **Linux/macOS**:
  1. Open Terminal.
  2. Run: `ifconfig` (or `ip addr show` if ifconfig is not available).
  3. Look for the IP under "inet" for your active interface (e.g., en0 for Wi-Fi, usually something like 192.168.1.100). Use this as `HOST`.

- **Other Scenarios**:
  - **Same Machine Testing**: Keep `HOST = '127.0.0.1'` (localhost). Run server in one terminal, clients in others.
  - **Different Machines on LAN**: Ensure all devices are on the same network (e.g., same Wi-Fi). Set `HOST` to the server's LAN IP (from above). Clients must use the same IP to connect.
  - **Firewall Issues**: If connections fail, temporarily disable firewalls or allow port 5000 (the default `PORT`).
  - **Public IP/Internet**: Not recommended for this simple setup (requires port forwarding and security considerations). Stick to LAN for safety.
  - **Mobile Devices**: If running client on a phone (e.g., via Termux on Android), use the server's LAN IP and ensure Python is installed.

Update the `HOST` variable at the top of both scripts before running. The `PORT` (5000) can be changed if needed, but ensure it's the same in both files and not in use by another application.

## Usage
1. **Start the Server**:
   - Open a terminal/command prompt.
   - Navigate to the project directory.
   - Run: `python server.py`.
   - The server will listen for connections and display a startup message.
   
![Server Startup](screenshots/server_startup.png)

2. **Start Clients**:
   - On the same or different machines, open a new terminal.
   - Run: `python client.py`.
   - You'll see a connection message and can start typing messages.
   - Run multiple clients to simulate a chat room.
   
![Client Chat](screenshots/client_chat.png)

3. **Chatting**:
   - Type messages and press Enter to send.
   - Use 'info' to display server details (IP, port, and a fun message).
   - Use 'exit' or Ctrl+C to disconnect a client.
   - Server broadcasts messages with sender info (e.g., [192.168.1.100:12345] > Hello!).

![Multi-Client Chat](screenshots/multi_client.png)

4. **Shutdown**:
   - On the server: Press Ctrl+C to gracefully shut down and notify clients.
   - Clients will detect server disconnection and exit.

![Server Shutdown](screenshots/server_shutdown.png)

## Troubleshooting
- **Connection Refused**: Ensure the server is running, IP/Port match, and no firewall blocks port 5000.
- **Address Already in Use**: Wait a few seconds after shutting down the server, or change the port.
- **Disconnected Unexpectedly**: Check network stability or if the server crashed.
- For more issues, check console output for errors.

## License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.



