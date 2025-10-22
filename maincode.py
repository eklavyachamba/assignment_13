#Name-Eklavya Chauhan
#Roll No.-2311067
import math
import matplotlib.pyplot as plt
from mylib import ForwardEuler, PredictorCorrector

# ==============================================================
# Differential Equation 1
# dy/dx = y - x^2 , y(0) = 0 , Range: [0, 2]
# Analytical: y(x) = x^2 + 2x + 2 - 2 * e^x
# ==============================================================
def f1(x, y):
    return y - x**2

def y1_true(x):
    return x**2 + 2*x + 2 - 2 * math.exp(x)

# ==============================================================
# Differential Equation 2
# dy/dx = (x + y)^2 , y(0) = 1 , Range: [0, π/5]
# Analytical: y(x) = tan(x + π/4) - x
# ==============================================================
def f2(x, y):
    return (x + y)**2

def y2_true(x):
    return math.tan(x + math.pi/4) - x

# --------------------------------------------------------------
# Common Parameters
# --------------------------------------------------------------
h = 0.1
outfile = "output1.txt"
open(outfile, "w").close()   # clear previous output

# ==============================================================
# CASE 1: Equation 1  (y' = y - x^2)
# ==============================================================
x0_1, y0_1, b1 = 0, 0, 2

xs_euler_1, ys_euler_1, ys_true_1 = ForwardEuler(f1, x0_1, y0_1, h, b1, outfile, y_true=y1_true).solve(plot=False)
xs_pc_1, ys_pc_1, _ = PredictorCorrector(f1, x0_1, y0_1, h, b1, outfile, y_true=y1_true).solve(plot=False)

# ==============================================================
# CASE 2: Equation 2  (y' = (x + y)^2)
# ==============================================================
x0_2, y0_2, b2 = 0, 1, math.pi/5

xs_euler_2, ys_euler_2, ys_true_2 = ForwardEuler(f2, x0_2, y0_2, h, b2, outfile, y_true=y2_true).solve(plot=False)
xs_pc_2, ys_pc_2, _ = PredictorCorrector(f2, x0_2, y0_2, h, b2, outfile, y_true=y2_true).solve(plot=False)

# ==============================================================
# Summary Comparison at final points
# ==============================================================
with open(outfile, "a") as f:
    f.write("== Final Comparison Summary ==\n\n")

    # Equation 1
    true_val_1 = y1_true(b1)
    y_euler_1 = ys_euler_1[-1]
    y_pc_1 = ys_pc_1[-1]

    f.write("Equation 1: dy/dx = y - x^2 , y(0)=0 , Range [0, 2]\n")
    f.write(f"Analytical y(2) = {true_val_1:.8f}\n")
    f.write(f"Forward Euler y(2) = {y_euler_1:.8f}\n")
    f.write(f"Predictor–Corrector y(2) = {y_pc_1:.8f}\n")
    f.write(f"Euler Absolute Error = {abs(true_val_1 - y_euler_1):.8e}\n")
    f.write(f"Predictor–Corrector Absolute Error = {abs(true_val_1 - y_pc_1):.8e}\n")
    f.write("="*80 + "\n\n")

    # Equation 2
    true_val_2 = y2_true(b2)
    y_euler_2 = ys_euler_2[-1]
    y_pc_2 = ys_pc_2[-1]

    f.write("Equation 2: dy/dx = (x + y)^2 , y(0)=1 , Range [0, π/5]\n")
    f.write(f"Analytical y(π/5) = {true_val_2:.8f}\n")
    f.write(f"Forward Euler y(π/5) = {y_euler_2:.8f}\n")
    f.write(f"Predictor–Corrector y(π/5) = {y_pc_2:.8f}\n")
    f.write(f"Euler Absolute Error = {abs(true_val_2 - y_euler_2):.8e}\n")
    f.write(f"Predictor–Corrector Absolute Error = {abs(true_val_2 - y_pc_2):.8e}\n")
    f.write("="*80 + "\n\n")

    # ==============================================================
    # Step-by-step table: Analytical vs Euler vs PC
    # ==============================================================
    f.write("== Analytical vs Forward Euler vs Predictor–Corrector (Step-by-Step) ==\n\n")

    # Equation 1
    f.write("Equation 1:\n")
    f.write(f"{'n':<6}{'x_n':<12}{'Analytical':<18}{'Euler':<18}{'PC':<18}{'Abs Error (PC)':<18}\n")
    f.write("-"*90 + "\n")
    for n, (xi, ye, yp, yt) in enumerate(zip(xs_euler_1, ys_euler_1, ys_pc_1, ys_true_1)):
        f.write(f"{n:<6}{xi:<12.6f}{yt:<18.8f}{ye:<18.8f}{yp:<18.8f}{abs(yp-yt):<18.8e}\n")
    f.write("="*90 + "\n\n")

    # Equation 2
    f.write("Equation 2:\n")
    f.write(f"{'n':<6}{'x_n':<12}{'Analytical':<18}{'Euler':<18}{'PC':<18}{'Abs Error (PC)':<18}\n")
    f.write("-"*90 + "\n")
    for n, (xi, ye, yp, yt) in enumerate(zip(xs_euler_2, ys_euler_2, ys_pc_2, ys_true_2)):
        f.write(f"{n:<6}{xi:<12.6f}{yt:<18.8f}{ye:<18.8f}{yp:<18.8f}{abs(yp-yt):<18.8e}\n")
    f.write("="*90 + "\n\n")
    f.write("Observation: Predictor–Corrector gives much smaller error at every step.\n")
    f.write("="*90 + "\n")

print("✅ Results written to", outfile)

# ==============================================================
# Plotting both methods with analytical solution
# ==============================================================
num_points = 500  # smooth curve

# Analytical curve for Equation 1
x_analytical_1 = [x0_1 + i*(b1-x0_1)/num_points for i in range(num_points + 1)]
y_analytical_1 = [y1_true(x) for x in x_analytical_1]

plt.figure(figsize=(7, 5))
plt.plot(xs_euler_1, ys_euler_1, 'o-', label="Forward Euler", markersize=5)
plt.plot(xs_pc_1, ys_pc_1, 's-', label="Predictor–Corrector", markersize=5, color='darkorange')
plt.plot(x_analytical_1, y_analytical_1, '-', label="Analytical", color='green')
plt.title("Equation 1: y' = y - x^2")
plt.xlabel("x")
plt.ylabel("y")
plt.grid(True, linestyle='--', alpha=0.6)
plt.legend()
plt.tight_layout()
plt.show()

# Analytical curve for Equation 2
x_analytical_2 = [x0_2 + i*(b2-x0_2)/num_points for i in range(num_points + 1)]
y_analytical_2 = [y2_true(x) for x in x_analytical_2]

plt.figure(figsize=(7, 5))
plt.plot(xs_euler_2, ys_euler_2, 'o-', label="Forward Euler", markersize=5)
plt.plot(xs_pc_2, ys_pc_2, 's-', label="Predictor–Corrector", markersize=5, color='darkorange')
plt.plot(x_analytical_2, y_analytical_2, '-', label="Analytical", color='green')
plt.title("Equation 2: y' = (x + y)^2")
plt.xlabel("x")
plt.ylabel("y")
plt.grid(True, linestyle='--', alpha=0.6)
plt.legend()
plt.tight_layout()
plt.show()
