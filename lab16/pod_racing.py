import math
from dataclasses import dataclass
from pathlib import Path
from textwrap import fill
from typing import Callable

import matplotlib.pyplot as plt


@dataclass
class Pod:
    name: str
    velocity_at: Callable[[float], float]

    def trajectory(self, total_time, dt):
        if not math.isfinite(total_time) or total_time < 0:
            raise ValueError("Total time must be finite and nonnegative")
        if not math.isfinite(dt) or dt <= 0:
            raise ValueError("Time step must be finite and positive")
        distance = 0
        points = [(0, 0)]
        for step in range(math.ceil(total_time / dt)):
            t = step * dt
            end = min((step + 1) * dt, total_time)
            distance += (self.velocity_at(t) + self.velocity_at(end)) / 2 * (end - t)
            points.append((end, distance))
        return points


racers = [
    Pod("Solid Performer", lambda t: t if t < 20 else 20),
    Pod("Slow Starter", lambda t: 0 if t < 30 else min(25, (t - 30) / 2)),
    Pod("To Infinity and Beyond", lambda t: t * 0.75),
    Pod("Jerky", lambda t: 15 if (t // 10) % 2 == 0 else -5),
    Pod("Sunshine Sprint", lambda t: min(30, 2 * t)),
    Pod("Comeback Kid", lambda t: -4 if t < 20 else min(35, (t - 20) * 1.5)),
    Pod("Gentle Cruise", lambda t: 8 + 4 * math.sin(t / 6)),
]


def print_trajectories(pods, total_time, dt):
    for pod in pods:
        print(f"Trajectory for {pod.name}:")
        for t, d in pod.trajectory(total_time, dt):
            print(f"  At t={t}s: {d}m")
        print()


def plot_trajectories(pods, total_time, dt):
    plt.figure(figsize=(10, 6), facecolor="#fff8fc")
    plt.gca().set_facecolor("#ffffff")

    colors = ["#ed3c67", "#f39b16", "#d9af00", "#20a879", "#168fe0", "#7155d9", "#d950be"]

    for index, pod in enumerate(pods):
        times, distances = zip(*pod.trajectory(total_time, dt))
        plt.plot(
            times,
            distances,
            label=pod.name,
            color=colors[index % len(colors)],
        )

    plt.xlabel("Time (s)")
    plt.ylabel("Distance (m)")
    plt.title("Pod Racing Trajectories")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.show()


def plot_race_dashboard(pods, total_time, dt, show=True, save_path=None):
    """Compare race progress, velocity, and final standings in one figure."""
    if not pods:
        raise ValueError("Include at least one pod")
    colors = ["#ed3c67", "#f39b16", "#d9af00", "#20a879", "#168fe0", "#7155d9", "#d950be"]
    line_styles = ["-", "--", "-.", ":"]
    fig = plt.figure(figsize=(14, 8), facecolor="#fff8fc", layout="constrained")
    grid = fig.add_gridspec(2, 2, width_ratios=[1.4, 1.2])
    position_ax = fig.add_subplot(grid[0, 0])
    velocity_ax = fig.add_subplot(grid[1, 0])
    ranking_ax = fig.add_subplot(grid[:, 1])
    fig.suptitle("Pod Racing: A Rainbow Finish", fontsize=20, fontweight="bold")

    standings = []
    for index, pod in enumerate(pods):
        times, positions = zip(*pod.trajectory(total_time, dt))
        velocities = [pod.velocity_at(t) for t in times]
        color = colors[index % len(colors)]
        style = line_styles[index % len(line_styles)]
        position_ax.plot(times, positions, color=color, linestyle=style,
                         linewidth=2, label=pod.name)
        velocity_ax.plot(times, velocities, color=color, linestyle=style,
                         linewidth=2, label=pod.name)
        standings.append((pod.name, positions[-1], color))

    position_ax.set(title="Who is ahead during the race?",
                    xlabel="Time (s)", ylabel="Position from start (m)")
    position_ax.legend(fontsize=8, loc="upper left")
    velocity_ax.set(title="Who speeds up, slows down, or reverses?",
                    xlabel="Time (s)", ylabel="Velocity (m/s)")
    velocity_ax.axhline(0, color="#665a38", linewidth=0.8)

    # Largest final position goes at the top, with colors matching the lines.
    standings.sort(key=lambda result: result[1], reverse=True)
    names = [fill(name, width=15) for name, _, _ in standings]
    values = [position for _, position, _ in standings]
    bars = ranking_ax.barh(range(len(names)), values,
                           color=[color for _, _, color in standings],
                           edgecolor="#493953", height=0.6)
    ranking_ax.set_yticks(range(len(names)), names)
    ranking_ax.invert_yaxis()
    ranking_ax.bar_label(bars, labels=[f"{value:,.0f} m" for value in values],
                         padding=6, fontsize=10)
    low, high = min(0, min(values)), max(0, max(values))
    margin = max(1, (high-low) * 0.22)
    ranking_ax.set_xlim(low-margin if low < 0 else 0, high+margin)
    ranking_ax.set(title=f"Final standings at {total_time:g} seconds",
                   xlabel="Position from start (m)")

    for ax in (position_ax, velocity_ax, ranking_ax):
        ax.set_facecolor("#ffffff")
        ax.grid(axis="x" if ax is ranking_ax else "both", alpha=0.2)
        ax.set_axisbelow(True)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)

    if save_path is None:
        save_path = Path(__file__).resolve().parent / "race_dashboard.png"
    fig.savefig(save_path, dpi=180)
    if show:
        plt.show()
    return fig


if __name__ == "__main__":
    plot_race_dashboard(racers, total_time=120, dt=1)
