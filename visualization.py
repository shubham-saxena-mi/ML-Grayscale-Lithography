import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator


def standard_settings(ax,y):
    ax.yaxis.set_major_locator(MultipleLocator(200))  # tick after every 200 units
    ax.set_ylim(y.min() - 500, y.max() + 500)
    ax.set_xlabel('lateral distance (mm)')
    ax.set_ylabel('height (nm)')
    plt.legend()


def plot_profile(x, y):
    fig, ax = plt.subplots()
    ax.plot(x, y)
    standard_settings(ax,y)

    return fig, ax


def plot_profile_with_spline(ax, x, y, y_spline, x0, xm, x1, y0, ym, y1, peaks_indices):
    fig, ax = plt.subplots()
    ax.plot(x, y, label="Measured profile")
    ax.plot(x, y_spline, color='red', label="Fitted spline")

    # Highlight the points with a red dot
    ax.scatter(x0, y0, color='red', s=50, zorder=5)
    ax.scatter(xm, ym, color='red', s=50, zorder=5)
    ax.scatter(x1, y1, color='red', s=50, zorder=5)

    ax.scatter(x.iloc[peaks_indices], 
            y.iloc[peaks_indices], color='black', s=50, zorder=5)

    standard_settings(ax,y)


def plot_wafer_bow_removed(x, y, y_no_bow):
    fig, ax = plt.subplots()
    ax.axhline(y = 0, color = 'r', linestyle = '-')
    ax.plot(x, y_no_bow)

    standard_settings(ax,y)


def save_plot(fig, path):
    plt.savefig(path)
    plt.close(fig)