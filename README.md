Dynamic Systems Lagrangian Calculator
Project Overview
This repository hosts a robust Python-based symbolic calculator designed to automatically 
derive the Lagrangian dynamics equations for multi-link mechanical systems, 
such as robotic manipulators and double pendulums. Utilizing the powerful SymPy library, 
the tool generates the complete, nonlinear equations of motion (EOMs) in a simplified, ready-to-use format.
The primary goal of this project is to provide engineers and researchers with accurate, 
high-fidelity dynamic models crucial for the design, simulation, and implementation of advanced control systems and inverse kinematics solutions.
Key FeaturesSymbolic Derivation: Automatically calculates the Lagrangian ($\mathcal{L} = T - V$) and applies the Euler-Lagrange equations to find the generalized forces ($\tau_i$).
High Fidelity EOMs: Output equations are organized by dynamic components:
Inertia Matrix (Mass Matrix $M(\mathbf{q})$)
Coriolis and Centrifugal Terms ($\mathbf{C}(\mathbf{q}, \dot{\mathbf{q}})\dot{\mathbf{q}}$)
Gravitational Vector ($\mathbf{G}(\mathbf{q})$)
Two-Degree-of-Freedom (2-DOF) Focus: Currently optimized for 2-link systems (e.g., planar robotic arms, double pendulums) with plans for $N$-DOF expansion.Code Flexibility: The derived equations are output as simplified symbolic expressions, easily convertible into numerical functions for integration with MATLAB, Simulink, or other high-performance control environments.Educational Tool: Provides a clear, step-by-step symbolic breakdown of the dynamics derivation, serving as an excellent learning resource for analytical mechanics.
 ApplicationsThis tool is invaluable for tasks requiring precise dynamic modeling:Control System Design:
 Provides the fundamental dynamic model $\mathbf{\tau} = M(\mathbf{q})\ddot{\mathbf{q}} + \mathbf{C}(\mathbf{q}, \dot{\mathbf{q}})\dot{\mathbf{q}} + \mathbf{G}(\mathbf{q})$ necessary for:
 Computed Torque Control (CTC)Model Predictive Control (MPC)Adaptive and Robust Control Strategies.
 Inverse Dynamics & Kinematics: Essential for trajectory planning and motion control in robotics.

Simulation & Analysis: Enables high-accuracy numerical simulation of the system's behavior under various external forces and control inputs.

Applications for Engineers, Robotics, and Mechatronics
This project is a critical tool for Mechanical, Robotics, Control, and Mechatronics engineers. The primary use of this tool lies in the development of advanced controllers for complex dynamic systems.

By possessing accurate dynamic equations (including Inertia, Coriolis, Centrifugal, and Gravitational terms), engineers can:

Design Model-Based Controllers (such as Computed Torque Control, or CTC) that offer significantly superior performance compared to traditional PID controllers in non-linear environments.

Develop precise models for Forward and Inverse Kinematics to ensure high-accuracy robot movement and positioning.

Run high-fidelity Dynamic Simulations in platforms like MATLAB/Simulink to thoroughly analyze system behavior before hardware implementation.

Critical Importance for Real-World Robotics
This project is crucial for any robotic arm project at any scale. These derived equations are directly used to develop control packages within the ROS (Robot Operating System) environment .

Control systems developed using these precise models dramatically enhance the robot's ability to perform delicate tasks, precise load manipulation, and suppress unwanted oscillations in real-world physical environments.

By eliminating manual calculation errors, this tool empowers engineers to focus their efforts on optimizing the performance and stability of the control system.


Installation and Usage
The project is built entirely on Python and requires the SymPy library.

Prerequisites
Ensure you have Python installed.

python --version

Installation
Clone the repository and install dependencies:

git clone https://github.com/Sepehryi1/Lagrangian-calculator-for-robotic-arms

cd Lagrangian-calculator-for-robotic-arms

pip install sympy


 Running the CalculatorDetailed instructions on defining your system's parameters (masses $m_i$, lengths $A_i$, and generalized coordinates $\theta_i$) and running the script are provided in the documentation within the repository.

 python lagrangian_solver.py
# The output will print the symbolic expressions for tau1 and tau2.

ContributingContributions are welcome! If you have suggestions for expanding to $N$-DOF systems, improving simplification algorithms, or adding export functionalities, please open an issue or submit a pull request.

Author: syahhyaei@gmail.com
