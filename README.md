# Breakout Game — Python

A classic Breakout arcade game built from scratch in Python using the `graphics.py` 
library. Control a paddle to bounce a ball and destroy all the blocks before it 
hits the floor.

## Gameplay
- Press **L** to start
- Use **← →** arrow keys to move the paddle
- Destroy all blocks to spawn a new wave
- Ball speeds up slightly with each paddle hit
- Press **Q** to quit at any time
- Press **R** to restart after game over

## Features
- Object-oriented design with custom `Vcircle` and `Block` classes
- Dynamic block spawning that scales to window width
- Score tracker
- Progressive difficulty — ball accelerates over time
- Restart/quit end screen

## Requirements
- Python 3
- `graphics.py` (John Zelle's graphics library)

## How to Run
```bash
python breakout.py
```
> Make sure `graphics.py` is in the same folder as the game file.

## Preview
![Breakout Game](preview.png)
