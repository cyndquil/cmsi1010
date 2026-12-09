"""A filled rectangle with an outline, using my pink color settings."""
import pygame

SCREEN_WIDTH, SCREEN_HEIGHT = 1200, 600
SHAPE_WIDTH, SHAPE_HEIGHT = 500, 50
BORDER_THICKNESS = 10
SHAPE_FILL_COLOR = (255, 0, 255)
SHAPE_BORDER_COLOR = (0, 0, 0)
BACKGROUND_COLOR = (255, 192, 203)


def draw_scene(screen):
    screen.fill(BACKGROUND_COLOR)
    rectangle = pygame.Rect(
        (screen.get_width() - SHAPE_WIDTH) // 2,
        (screen.get_height() - SHAPE_HEIGHT) // 2,
        SHAPE_WIDTH,
        SHAPE_HEIGHT,
    )
    pygame.draw.rect(screen, SHAPE_FILL_COLOR, rectangle)
    pygame.draw.rect(screen, SHAPE_BORDER_COLOR, rectangle, BORDER_THICKNESS)


def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("My Pink Rectangle")
    clock = pygame.time.Clock()
    draw_scene(screen)
    pygame.display.flip()

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        clock.tick(60)
    pygame.quit()


if __name__ == "__main__":
    main()
