"""Animate the racing pods with a live leaderboard and pause/resume."""
from pathlib import Path

import pygame

from pod_racing import racers

WIDTH, HEIGHT = 1100, 720
TOTAL_TIME = 120
PLAYBACK_SPEED = 8
COLORS = [(237, 60, 103), (243, 155, 22), (217, 175, 0), (32, 168, 121),
          (22, 143, 224), (113, 85, 217), (217, 80, 190)]
OUTPUT_DIR = Path(__file__).resolve().parent


def position_at(points, time):
    """Interpolate between precomputed one-second samples."""
    index = min(int(time), len(points) - 1)
    if index == len(points) - 1:
        return points[index][1]
    start, finish = points[index], points[index + 1]
    fraction = (time - start[0]) / (finish[0] - start[0])
    return start[1] + fraction * (finish[1] - start[1])


def draw_race(screen, trajectories, time, paused, font, small):
    screen.fill((255, 250, 225))
    screen.blit(font.render("Rainbow Pod Race", True, (30, 30, 30)), (25, 18))
    message = "FINISHED" if time >= TOTAL_TIME else "PAUSED" if paused else "RACING"
    screen.blit(small.render(f"{time:05.1f} / {TOTAL_TIME}s  |  {message}", True,
                            (30, 30, 30)), (25, 59))
    positions = [position_at(points, time) for points in trajectories]
    low = min(0, min(distance for points in trajectories for _, distance in points))
    high = max(distance for points in trajectories for _, distance in points)
    left, right = 60, 725
    track_top, lane_height = 120, 76
    for index, (pod, distance) in enumerate(zip(racers, positions)):
        y = track_top + index * lane_height
        pygame.draw.line(screen, (220, 212, 180), (left, y + 26), (right, y + 26), 2)
        x = left + (distance - low) / max(1, high - low) * (right - left)
        color = COLORS[index % len(COLORS)]
        pygame.draw.ellipse(screen, color, (round(x)-17, y+14, 34, 23))
        pygame.draw.circle(screen, (255, 255, 255), (round(x), y+20), 6)
        screen.blit(small.render(pod.name, True, (30, 30, 30)), (left, y-6))
    pygame.draw.line(screen, (40, 40, 40), (right+20, 112), (right+20, 650), 3)
    screen.blit(small.render("Leaderboard", True, (30, 30, 30)), (795, 110))
    standings = sorted(enumerate(positions), key=lambda pair: pair[1], reverse=True)
    for rank, (index, distance) in enumerate(standings, start=1):
        y = 153 + (rank-1)*67
        color = COLORS[index % len(COLORS)]
        pygame.draw.circle(screen, color, (805, y+9), 6)
        name = racers[index].name
        if len(name) > 24:
            name = name[:21] + "..."
        screen.blit(small.render(f"{rank}. {name}", True, (30, 30, 30)), (822, y))
        screen.blit(small.render(f"{distance:,.1f} m", True, (30, 30, 30)), (822, y+23))
    screen.blit(small.render("Space: pause/resume   R: restart   Esc: quit", True,
                            (30, 30, 30)), (25, HEIGHT-35))


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Rainbow Pod Race")
    clock = pygame.time.Clock()
    font, small = pygame.font.Font(None, 36), pygame.font.Font(None, 22)
    trajectories = [pod.trajectory(TOTAL_TIME, 1) for pod in racers]
    time, paused, running = 0, False, True
    while running:
        seconds = min(clock.tick(60) / 1000, 0.05)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_SPACE:
                    paused = not paused
                elif event.key == pygame.K_r:
                    time, paused = 0, False
        if not paused:
            time = min(TOTAL_TIME, time + seconds * PLAYBACK_SPEED)
        draw_race(screen, trajectories, time, paused, font, small)
        pygame.display.flip()
    pygame.quit()


if __name__ == "__main__":
    main()
