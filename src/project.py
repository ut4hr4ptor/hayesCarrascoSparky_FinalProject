import pygame


def main():
    pygame.init()
    pygame.display.set_caption("Guess the Parrot")

    # Settings - detects screen size
    screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
    screen_width, screen_height = screen.get_size()
    
    # Display colors
    WHITE = (255, 255, 255)
    BLACK = (30, 30, 30)
    BLUE = (50, 120, 220)
    GREEN = (50, 180, 80)
    RED = (220, 60, 60)
    GRAY = (180, 180, 180)

    # Text fonts
    title_font = pygame.font.SysFont("trebuchetms", 75)
    answer_font = pygame.font.SysFont("trebuchetms", 45)
    feedback_font = pygame.font.SysFont("trebuchetms", 55)

    # Parrot image
    lovebird_img = pygame.image.load("lovebird.jpg")
    
    original_width, original_height = lovebird_img.get_size()
    
    new_height = int(screen_height *0.42)
    new_width = int(original_width * (new_height / original_height))
    
    lovebird_img = pygame.transform.scale(
        lovebird_img, (new_width, new_height)
    )

    # Answer choices
    answers = ["Lovebird", "Conure", "Budgie"]
    correct_answer = "Lovebird"

    # Buttons
    button_width = int(screen_width * 0.24)
    button_height = int(screen_height * 0.12)

    button_y = int(screen_height * 0.68)

    spacing = (screen_width - (3 *button_width)) // 4

    buttons = [
        pygame.Rect(
            spacing + i *(button_width + spacing),
            button_y,
            button_width,
            button_height
        )
        for i in range(3)
    ]

    score = 0
    answered = False
    feedback = ""

    running = True

    while running:
        screen.fill(WHITE)

        # Render title
        title = title_font.render(
            "GUESS THE PARROT!", True, BLACK
            )
        screen.blit(
            title,
            title.get_rect(
                center=(screen_width // 2, int(screen_height * 0.08))
            )
        )

        # Render parrot image
        image_rect = lovebird_img.get_rect(
            center=(screen_width // 2, int(screen_height * 0.34))
        )            
        screen.blit(lovebird_img, image_rect)

        # Render question
        question = answer_font.render(
            "What species of parrot is this?", True, BLACK
        )
        screen.blit(question, question.get_rect(
            center=(screen_width // 2, int(screen_height * 0.61))
        )
        )

        # Render answer buttons
        for i, button in enumerate(buttons):
            if answered and answers[i] == correct_answer:
                color = GREEN
            else:
                color = BLUE

            pygame.draw.rect(screen, color, button, border_radius=20)

            answer_text = answer_font.render(
                answers[i], True, WHITE
            )

            screen.blit(
                answer_text,
                answer_text.get_rect(center=button.center)
            )

        # Render score
        score_text = answer_font.render(
            f"Score: {score}", True, BLACK
        )
        screen.blit(score_text, (50, 40))

        # Render feedback
        if answered:
            feedback_text = feedback_font.render(
                feedback, True, GREEN if feedback.startswith("Correct") else RED
            )
            screen.blit(
                feedback_text,
                feedback_text.get_rect(
                    center=(screen_width // 2, int(screen_height * 0.88))
            )
            )
        pygame.display.flip()

        # Event loop
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False

            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if not answered:
                    for i, button in enumerate(buttons):
                        if button.collidepoint(event.pos):
                                
                            if answers[i] == correct_answer:
                                feedback = "Correct! This is a Peach-faced Lovebird."
                                score += 1
                            else:
                                feedback = "Incorrect! Try again later!"
                            answered = True
    pygame.quit()

if __name__ == "__main__":
    main()