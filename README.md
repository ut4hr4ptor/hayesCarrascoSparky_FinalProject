# Guess the Parrot (hayesCarrascoSparky_FinalProject)

## Demo
Demo Video: https://youtu.be/WeiX2u39uOY?si=9k6z9hiHIeQ4dYJQ

## GitHub Repository
GitHub Repo: https://github.com/ut4hr4ptor/hayesCarrascoSparky_FinalProject/

## Description
Guess the Parrot is an interactive trivia game developed using Python and the Pygame library. Its purpose is to test the player's knowledge of different parrot species by displaying pictures of parrots and asking the player to identify which species is being shown. Players are given three multiple-choice answers and must select the correct answer species. The game instantly provides feedback once an answer is clicked, letting the player know whether their answer was correct or not. Players also earn a point for each correctly identified parrot, with a displayed total score throughout the game.

The current version of the game features a Peach-faced Lovebird as its example question, with three answers: Lovebird, Conure, and Budgie. When the player clicks on an answer, the game highlights the button in green if it is correct, and shows feedback below the buttons. The game is fullscreen, automatically detecting the user's device resolution so that the interface can adjust to different monitor sizes. Players can leave the game by pressing the Escape key.

The game's main logic is contained within the src/project.py file. The Python file initiates Pygame, creates the game window, defines the colors and fonts to be displayed, loads and scales the parrot image, and then creates the answer buttons. It also contains the main game loop function, which checks answers, updates the score, and displays feedback.

The lovebird.jpg image file provides the visual content for the game's question. It is an image of the developer's pet peach-faced lovebird.

The requirements.txt file lists what pip add-ons are necessary for the game's functionality.

Finally, the proposal.md file serves as the original information sheet of this project's intended goals and functions.

## Future Improvements
There are several opportunities to further develop and expand Guess the Parrot in the future, such as adding more parrot species and creating more questions, which was the original goal of the project. Adding background music and bird chirps would make the game feel more entertaining, and SFX whenever a correct or incorrect answer is pressed would serve as an audio queue for the player to know whether they are making good progress or not.

## Resources used:
- https://www.youtube.com/watch?si=mLF1NNc4oCd8LK4S&v=blLLtdv4tvo&feature=youtu.be
- https://www.youtube.com/watch?v=G8MYGDf_9ho
- https://www.youtube.com/watch?v=16DM5Eem0cI
- Kahoot (inspiration)
