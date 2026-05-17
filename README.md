
# Ocean Survival Game

This is a simple Ocean Survival Game made using Python and Pygame.

The player controls a character and moves through an underwater world while avoiding obstacles like fish, jellyfish, wall, and a monster.

The score increases continuously while the game is running, and the game ends when the player collides with the monster.

## Features

- Smooth player movement using arrow keys
- Moving fish, jellyfish, and wall obstacles
- Collision detection system
- Score system that increases over time
- Random enemy respawning
- Game over when touching the monster
- Simple arcade-style gameplay

## Collision System

The game uses `pygame.Rect.colliderect()` for real-time collision detection between the player and all interactive objects. 
Each collision triggers a specific in-game response depending on the object type:

Here’s a clean, professional version written in a clear “game mechanics” style:

- **Fish** → When the player collides with a fish, they become temporarily attached to it and move along with it horizontally.
- The player remains in this “stuck” state until the fish exits the screen.
-  During this time, the player can still regain control and break free by using movement keys, allowing them to reposition themselves back into the play area.

- **Jellyfish** → On collision, the player gets attached to the jellyfish and moves along with it vertically.
- This effect persists until the jellyfish leaves the visible frame.
- The player can still use directional inputs to escape and return to normal movement control.

- **Wall** → When the player touches a wall, they are displaced by a fixed distance in the opposite direction of movement,
  simulating a physical push-back effect that prevents overlap and enforces boundary resistance.
- **Monster** → Immediate game termination (Game Over condition), ending the session when contact occurs.

## Technologies Used

- Python
- Pygame
- Random module

## How to Run

1. Install Pygame:

pip install pygame

2. Run the Python file:

python game.py

## Controls

- Up Arrow Key → Move Up  
- Down Arrow Key → Move Down  
- Left Arrow Key → Move Left  
- Right Arrow Key → Move Right  

## What I Learned

- Pygame basics
- Game loops and rendering
- Collision detection using Rect
- Event handling for keyboard input
- Movement using vector logic (`move_ip`)
- Random positioning for enemies
- Score tracking system

