# Chat Application

## Description

Chat Application is a Python-based command-line application that enables real-time communication between multiple users using socket programming. The project follows a client-server architecture where the server manages connections and clients can send and receive messages instantly.

This project demonstrates the fundamentals of networking, multithreading, and real-time communication in Python.

## Features

- Real-time messaging
- Client-Server Architecture
- Multiple User Support
- Username Identification
- Message Broadcasting
- Multithreading for simultaneous communication
- User Join Notifications
- Exit Chat using /quit command
- Lightweight and easy to use

## Technologies Used

- Python 3
- Socket Programming
- Threading Module

## Prerequisites

Before running the project, ensure you have:

- Python 3 installed
- Command Prompt, PowerShell, or VS Code Terminal

## How to Run

### Step 1: Start the Server

Open a terminal and navigate to the project folder.

```bash
py server.py
```

Output:

```text
Server is running...
```

### Step 2: Start the Client

Open a new terminal and run:

```bash
py client.py
```

Enter your username when prompted.

```text
Enter your username: Swaraj
Connected to server!
```

### Step 3: Start Another Client

Open another terminal and run:

```bash
py client.py
```

Enter a different username.

```text
Enter your username: Sanket
Connected to server!
```

### Step 4: Start Chatting

```text
Swaraj: Hello Sanket!
Sanket: Hi Swaraj! How are you?
Swaraj: I'm doing great.
```

### Step 5: Exit the Chat

Type:

```text
/quit
```

The client will disconnect from the server.

## Example Output

```text
Server is running...

Connected with ('127.0.0.1', 52634)
Username: Swaraj

Connected with ('127.0.0.1', 52635)
Username: Sanket

Swaraj: Hello Sanket!
Sanket: Hi Swaraj! How are you?
Swaraj: I'm doing great.
```

## Learning Outcomes

Through this project, I learned:

- Socket Programming
- Networking Fundamentals
- Client-Server Architecture
- Multithreading in Python
- Real-Time Communication
- Handling Multiple Client Connections
- Message Broadcasting
- Error Handling in Network Applications

## Future Enhancements

- Graphical User Interface (Tkinter)
- Private Messaging
- Multiple Chat Rooms
- Message History
- File Sharing
- User Authentication
- Message Encryption

## Author

Swaraj Patil