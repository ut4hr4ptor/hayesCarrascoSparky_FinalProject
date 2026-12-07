import pygame


def main():
    pygame.init()
    pygame.display.set_caption("Guess the Parrot")
    resolution = (1920, 1080)
    pygame.display.set_mode(resolution)
    running = True
    while running:
        # Parrot game sequence
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
    pygame.quit()

    if __name__ == "__main__":
        main()