# Lab 16: Pod Racing

I simulated seven pods using velocity functions and a dataclass.

## Completed Challenges

1. Added Sunshine Sprint, Comeback Kid, and Gentle Cruise with different velocity functions.
2. Built a Pygame race animation.
3. Added pause/resume and restart controls.
4. Added a leaderboard based on each pod's position.
5. Created position, velocity, and final-ranking charts in a rainbow dashboard.

Run `python pod_racing.py` for the charts and saved race_dashboard.png.
Run `python pygame_race.py` for the animation.
Space pauses/resumes, R restarts, and Escape quits. Playback is eight times real time.

Position lines show how the race changes. The velocity plot explains speed
changes and backward movement. The bar chart is clearest for final standings.
Position is net distance from the start, not total path length.

I also updated the simulation to accept fractional time steps and finish
exactly at the requested time.

Chart references:
- https://matplotlib.org/stable/gallery/index.html
- https://matplotlib.org/stable/gallery/lines_bars_and_markers/barh.html
