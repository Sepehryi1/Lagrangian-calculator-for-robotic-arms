!pip install sympy
!pip install ipython
#Install the library. Run only once per system.
import sympy as sp
from sympy import sin, cos, Function, symbols, diff
from IPython.display import display, Math


# ---------------------------
# Enable LaTeX display
# ---------------------------
sp.init_printing(use_latex="mathjax")

# ---------------------------
# Time variable
# ---------------------------
t = symbols('t', real=True)

# ---------------------------
# Generalized coordinates
# ---------------------------
theta1 = Function('theta_1')(t)
theta2 = Function('theta_2')(t)

theta1_dot  = diff(theta1, t)
theta2_dot  = diff(theta2, t)
theta1_ddot = diff(theta1, t, 2)
theta2_ddot = diff(theta2, t, 2)

# ---------------------------
# Symbolic parameters
# ---------------------------
m1, m2 = symbols('m_1 m_2', real=True, positive=True)
A1, A2 = symbols('A_1 A_2', real=True, positive=True)
g      = symbols('g', real=True)

# ---------------------------
# Definition of Lagrangian L = T - V
# ---------------------------
L = (
# Kinetic energy of the first arm
    sp.Rational(1,2)*m1*A1**2*theta1_dot**2

    +
# Kinetic energy of the second arm
    sp.Rational(1,2)*m2*(
        A1**2*sin(theta1)**2*theta1_dot**2
        + A2**2*sin(theta1)**2*cos(theta2)**2*theta1_dot**2
        + 2*A1**2*A2**2*sin(theta1)**2*cos(theta2)*theta1_dot**2
        + A2**2*cos(theta1)**2*sin(theta2)**2*theta2_dot**2
    )

    +
    (
        A1**2*cos(theta2)**2*theta1_dot**2
        + A2**2*cos(theta2)**2*cos(theta1)**2*theta1_dot**2
        + 2*A1**2*A2**2*cos(theta2)*cos(theta1)**2*theta1_dot**2
        + A2**2*sin(theta2)**2*sin(theta1)**2*theta2_dot**2
    )

    +
    A2**2*cos(theta2)**2*theta2_dot**2

# Potential energy
    - m2*g*A2*sin(theta2)
)

display(Math(r"\Large \textbf{Lagrangian system:}"))
display(Math(sp.latex(L)))

# ---------------------------
# Derivation of Lagrange's equations
# ---------------------------
tau1_raw = diff(diff(L, theta1_dot), t) - diff(L, theta1)
tau2_raw = diff(diff(L, theta2_dot), t) - diff(L, theta2)

display(Math(r"\Large \textbf{Complete Equations (Comprehensive Version)}"))

display(Math(r"\tau_1 = " + sp.latex(tau1_raw)))
display(Math(r"\tau_2 = " + sp.latex(tau2_raw)))

# ---------------------------
# Summarizing and simplifying
# ---------------------------
from sympy.simplify.simplify import trigsimp

tau1_simple = sp.factor(sp.simplify(trigsimp(sp.expand(tau1_raw))))
tau2_simple = sp.factor(sp.simplify(trigsimp(sp.expand(tau2_raw))))

display(Math(r"\Large \textbf{Simplified equations (summary version)}"))

display(Math(r"\tau_1 = " + sp.latex(tau1_simple)))
display(Math(r"\tau_2 = " + sp.latex(tau2_simple)))

