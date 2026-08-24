# Home World RL Dashboard

Welcome to the Home World Reinforcement Learning Dashboard! 
This project implements various Reinforcement Learning algorithms (Tabular Q-Learning, Linear Q-Learning, and Deep Q-Networks) to solve a text-based adventure game called **Home World**.

> **Note**: This was originally a project from a course by MITx. The web interface and dashboard were created with the assistance of AI.

## Features
- **Algorithm Implementations**: Includes three distinct approaches to solving the MDP:
  - Tabular Q-Learning (`agent_tabular_ql.py`)
  - Linear Function Approximation (`agent_linear.py`)
  - Deep Q-Network (`agent_dqn.py`)
- **Interactive Web Dashboard**: A modern, Flask-based web application to view learning curves and interact with a live DQN agent as it solves quests.

## Map Layout
The game consists of a 2x2 grid of rooms, each with a specific object to interact with to complete quests:
```text
+----------------------+----------------------+
|                      |                      |
|       Garden         |       Living         |
|  (Exercise on Bike)  |   (Watch the TV)     |
|                      |                      |
+----------------------+----------------------+
|                      |                      |
|       Kitchen        |      Bedroom         |
|    (Eat an Apple)    |  (Sleep in the Bed)  |
|                      |                      |
+----------------------+----------------------+
```

## Installation

1. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the application:
   ```bash
   python app.py
   ```

3. Open your browser and navigate to `http://localhost:5000` to interact with the dashboard.

## Dashboard Interface
The interface allows you to:
- **Compare Learning Curves**: View the convergence graphs of the different RL agents.
- **Watch the Agent**: Initialize a game and step through the DQN agent's chosen actions to observe how it completes quests and navigates the environment.

## Technologies Used
- **Backend**: Python, PyTorch, Flask
- **Frontend**: Vanilla HTML/CSS/JS (Glassmorphism design aesthetic)
- **RL Concepts**: Epsilon-Greedy Exploration, Bellman Updates, Function Approximation
