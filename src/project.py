import pygame


def main():
    pygame.init()
    pygame.display.set_caption("Guess the Parrot")

    # Settings
    resolution = (1920, 1080)
    lovebird_img = pygame.image.load('lovebird.jpg')
    running = True
    while running:
        # Parrot game sequence
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
    pygame.quit()

    if __name__ == "__main__":
        main()