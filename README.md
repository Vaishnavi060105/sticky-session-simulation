# Sticky Sessions and Stateless Routing Simulation

## Task Overview

**Task Title:** Demonstrate Sticky Sessions and Stateless Routing

**Module:** Load Balancing & Scheduling Algorithms

**Difficulty:** Easy

### Task Objective

The objective of this task was to understand how load balancers manage user requests and maintain session persistence across multiple requests. The task required the implementation of a simulation demonstrating both Sticky Session routing and Stateless Routing behavior.

### Why This Task Matters

In distributed systems and web applications, user requests are often handled by multiple servers. Certain applications require session persistence, where a user consistently interacts with the same server throughout a session. Other applications use stateless architectures where requests can be processed by any available server. Understanding both approaches is important for designing scalable and reliable systems.

---

## Concepts Covered

* Sticky Sessions
* Stateless Routing
* Session Persistence
* Load Balancing
* User Request Routing
* Server Assignment Logic
* Distributed Systems Fundamentals

---

## What Was Required

The task required building a simulation that demonstrates:

### Sticky Session Behavior

A user should always be routed to the same server once a server has been assigned. This simulates session persistence commonly used in web applications.

### Stateless Routing Behavior

A user's requests can be routed to any available server without maintaining session information. This simulates stateless architectures commonly used in scalable cloud applications.

### Input Format

```json
{
    "user_id": 101
}
```

### Output Format

```json
{
    "user_id": 101,
    "assigned_server": "Server_A"
}
```

---

## What I Implemented

### Sticky Session Module

Developed a routing mechanism that maintains a mapping between users and assigned servers. Once a user is assigned to a server, all subsequent requests from the same user are routed to that server, ensuring session persistence.

### Stateless Routing Module

Implemented a routing mechanism where each request is treated independently. The system dynamically selects a server for every request without storing user-session information.

### Server Simulation

Created a virtual environment consisting of multiple servers:

* Server_A
* Server_B
* Server_C

The simulation demonstrates how requests are distributed under different routing strategies.

### Request Processing Logic

Implemented user request handling using a sample user ID. Multiple requests were generated to observe routing behavior under both sticky and stateless modes.

### Testing and Verification

Performed multiple test runs to verify:

* Consistent routing in Sticky Session mode.
* Dynamic routing in Stateless mode.
* Correct server assignment outputs.
* Compliance with task acceptance criteria.

---

## Key Results

### Sticky Session Results

The same user was consistently routed to the same server across all requests, demonstrating successful session persistence.

### Stateless Routing Results

The same user was routed to different servers across requests, demonstrating successful stateless load balancing behavior.

### Acceptance Criteria Achieved

✔ Sticky sessions route users consistently.

✔ Stateless routing allows requests to be handled by any available server.

✔ Simulation program successfully implemented.

✔ Comparison between both routing methods completed.

✔ README documentation completed.

✔ Screenshots generated for demonstration.

---

## Technologies Used

* Python
* VS Code
* Git
* GitHub

---

## Project Structure

sticky-session-simulation/

├── sticky_session.py

├── stateless_routing.py

├── main.py

├── README.md

└── requirements.txt

---

## Conclusion

This project successfully demonstrates the difference between Sticky Sessions and Stateless Routing in load balancing environments. Through the simulation, session persistence and request distribution behaviors were observed and verified. The implementation provides a clear understanding of how routing strategies affect user experience and server utilization in distributed systems.
