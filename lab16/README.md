# Lab 16: Pod Racing

I used a dataclass and velocity functions to simulate four racing pods.
The program estimates each pod's position over time.

## Final Challenge: Other Visualizations

I explored the Matplotlib gallery and made a rainbow-themed dashboard:

- Position lines show who is ahead and when the lead changes.
- Velocity lines show acceleration, stopping, and backward movement.
- A horizontal bar chart ranks the pods at the end of the simulation.

The bar chart is easiest for comparing final standings. The position graph
is better for following the whole race, and the velocity graph helps explain
why the lines change. Negative velocity moves a pod backward, so position
means net distance from the start, not total path length.

Run `python pod_racing.py`. It opens the dashboard and saves race_dashboard.png.
The original plot_trajectories and print_trajectories functions are also available.

References:
- https://matplotlib.org/stable/gallery/index.html
- https://matplotlib.org/stable/gallery/lines_bars_and_markers/barh.html
