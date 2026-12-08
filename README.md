# Guess the Parrot (hayesCarrascoSparky_FinalProject)

## Demo
Demo Video:

## GitHub Repository
GitHub Repo: https://github.com/ut4hr4ptor/hayesCarrascoSparky_FinalProject/

## Description
Guess the Parrot is an interactive trivia game developed using Python and the Pygame library. Its purpose is to test the player's knowledge of different parrot species by displaying pictures of parrots and asking the player to identify which species is being shown. Players are given three multiple-choice answers and must select the correct answer species. The game instantly provides feedback once an answer is clicked, letting the player know whether their answer was correct or not. Players also earn a point for each correctly identified parrot, with a displayed total score throughout the game.

The current version of the game features a Peach-faced Lovebird as its example question, with three answers: Lovebird, Conure, and Budgie. When the player clicks on an answer, the game highlights the button in green if it is correct, and shows feedback below the buttons. The game is fullscreen, automatically detecting the user's device resolution so that the interface can adjust to different monitor sizes. Players can leave the game by pressing the Escape key.

The game's main logic is contained within the src/project.py file. The Python file initiates Pygame, creates the game window, defines the colors and fonts to be displayed, loads and scales the parrot image, and then creates the answer buttons. It also contains the main game loop function, which checks answers, updates the score, and displays feedback.

The lovebird.jpg image file provides the visual content for the game's question
