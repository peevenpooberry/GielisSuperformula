# -------------------------
# Imports
# -------------------------
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider, RadioButtons

# -------------------------
# Constants
# -------------------------

# initial values
n1 = 1
n2 = 1
n3 = 1
a = 0.5
b = 0.5
m = 4

# -------------------------
# Formula
# -------------------------
def formula(n1: float, n2: float, n3: float, a: float, b: float, m: float, points: int):
    theta = np.linspace(0, 2* np.pi, points)
    radius = (abs(np.cos(m*theta / 4) / a) ** n2 +
              abs(np.sin(m * theta / 4) / b) ** n3) ** -(1/n1)
    return theta, radius

# -------------------------
# Plotting
# -------------------------
def plot_3d(fig, ax, n1, n2, n3, a, b, m):
    ax.cla()
    theta, r1 = formula(n1, n2, n3, a, b, m, 200)
    phi, r2 = formula(n1, n2, n3, a, b, m, 200)

    r1_grid, r2_grid = np.meshgrid(r1, r2)
    theta_grid, phi_grid = np.meshgrid(theta, phi)

    x = r1_grid * np.cos(theta_grid) * r2_grid * np.cos(phi_grid)
    y = r1_grid * np.sin(theta_grid) * r2_grid * np.cos(phi_grid)
    z = r2_grid * np.sin(phi_grid)

    surf = ax.plot_surface(x, y, z, cmap=plt.cm.YlGnBu_r, linewidth=0)
    ax.set_title("3D Gielis Superformula")
    ax.grid(False)
    fig.canvas.draw_idle()
    return surf


def plot_2d(fig, ax, n1, n2, n3, a, b, m):
    theta, radius = formula(n1, n2, n3, a, b, m, 1000)
    line, = ax.plot(theta, radius, color="navy")
    ax.set_title("2D Gielis Superformula")
    ax.grid(False)
    fig.canvas.draw_idle()
    return line


def add_ax(fig, mode, current_ax=None):
    for ax in fig.axes:
        if getattr(ax, "_is_plot_ax", False):
            fig.delaxes(ax)

    if mode == "3D":
        ax = fig.add_axes([0.45, 0.1, 0.5, 0.8], projection="3d")
    else:
        ax = fig.add_axes([0.45, 0.1, 0.5, 0.8], projection="polar")

    ax._is_plot_ax = True
    return ax


def initiate(fig):
    state = {
        "mode": "2D",
        "n1": n1, 
        "n2": n2, 
        "n3": n3,
        "a": a, 
        "b": b, 
        "m": m,
        "ax": add_ax(fig, "2D"),
        "plot_obj": None,
        "sliders": [],
        "radio": None
    }
    state["plot_obj"] = plot_2d(
                                fig, 
                                state["ax"], 
                                state["n1"], state["n2"], state["n3"],
                                state["a"], state["b"], state["m"]
                                )
    return state
    

def redraw(fig, state):
    if state["mode"] == "2D":
            state["ax"].cla()
            state["plot_obj"] = plot_2d(
                fig, state["ax"],
                state["n1"], state["n2"], state["n3"], 
                state["a"], state["b"], state["m"]
            )
    else:
        state["ax"].cla()
        state["plot_obj"] = plot_3d(
            fig, state["ax"],
            state["n1"], state["n2"], state["n3"], 
            state["a"], state["b"], state["m"]
        )

# -------------------------
# Sliders
# ------------------------
def rebuild_sliders(fig, state):
    for s in state["sliders"]:
        s.ax.remove()
    state["sliders"].clear()

    axis_color = "lightblue"
    x_pos = 0.05
    y_pos = 0.6
    length = 0.2
    width = 0.02


    n1_slider_ax  = fig.add_axes([x_pos, y_pos, length, width], facecolor=axis_color)
    n1_slider = Slider(n1_slider_ax, 'n1', valmin=0.1, valmax=10.0, valinit=n1, valstep=np.arange(stop=10.5, step=0.5))
    state["sliders"].append(n1_slider)
    n1_slider.on_changed(lambda val: update_slider(val, "n1", state, fig))
    
    n2_slider_ax  = fig.add_axes([x_pos, y_pos - 0.05, length, width], facecolor=axis_color)
    n2_slider = Slider(n2_slider_ax, 'n2', valmin=0.1, valmax=10.0, valinit=n2, valstep=np.arange(stop=10.5, step=0.5))
    state["sliders"].append(n2_slider)
    n2_slider.on_changed(lambda val: update_slider(val, "n2", state, fig))

    n3_slider_ax  = fig.add_axes([x_pos, y_pos - 0.05 * 2, length, width], facecolor=axis_color)
    n3_slider = Slider(n3_slider_ax, 'n3', valmin=0.1, valmax=10.0, valinit=n3, valstep=np.arange(stop=10.5, step=0.5))
    state["sliders"].append(n3_slider)
    n3_slider.on_changed(lambda val: update_slider(val, "n3", state, fig))

    a_slider_ax  = fig.add_axes([x_pos, y_pos - 0.05 * 3, length, width], facecolor=axis_color)
    a_slider = Slider(a_slider_ax, 'a', valmin=0.05, valmax=1.0, valinit=a, valstep=np.arange(stop=1.05, step=0.05))
    state["sliders"].append(a_slider)
    a_slider.on_changed(lambda val: update_slider(val, "a", state, fig))

    b_slider_ax  = fig.add_axes([x_pos, y_pos - 0.05 * 4, length, width], facecolor=axis_color)
    b_slider = Slider(b_slider_ax, 'b', valmin=0.05, valmax=1.0, valinit=b, valstep=np.arange(stop=1.05, step=0.05))
    state["sliders"].append(b_slider)
    b_slider.on_changed(lambda val: update_slider(val, "b", state, fig))

    m_slider_ax  = fig.add_axes([x_pos, y_pos - 0.05 * 5, length, width], facecolor=axis_color)
    m_slider = Slider(m_slider_ax, "m", valmin=1, valmax=10, valinit=m, valstep=np.arange(stop=11, step=2))
    state["sliders"].append(m_slider)
    m_slider.on_changed(lambda val: update_slider(val, "m", state, fig))


def update_slider(val, key, state, fig):
    state[key] = val
    redraw(fig, state)

# -------------------------
# Main
# ------------------------
def main():
    fig = plt.figure()
    fig.subplots_adjust(left=0.5, bottom=0.25)

    state = initiate(fig)

    radio_ax  = fig.add_axes([0.03, 0.7, 0.2, 0.2])
    radio = RadioButtons(radio_ax, 
                        ("2D", "3D"),
                        active = 0,
                        activecolor="red")
    state["radio"] = radio
    
    def on_mode_change(label):
        state["mode"] = label
        state["ax"] = add_ax(fig, label)
        rebuild_sliders(fig, state)
        redraw(fig, state)
        fig.canvas.draw_idle()
    
    radio.on_clicked(on_mode_change)

    rebuild_sliders(fig, state)

    plt.show()

if __name__ == "__main__":
    main()