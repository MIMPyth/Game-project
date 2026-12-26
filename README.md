# Pong

A very simple black and white Pong game for two players, made with Python and pygame.

Pong was my first programming project, in my first semester. This is a small, cleaned-up version of it.

![Screenshot of the game](screenshot.png)

## Run it

You need Python 3.10 or newer.

```
pip install -r requirements.txt
python pong.py
```

## Controls

| Player | Up | Down |
|---|---|---|
| Left | W | S |
| Right | Up arrow | Down arrow |

Close the window to quit.

## How it works

Everything is in `pong.py`. Each frame, the game loop reads the keys, moves the paddles and the ball, checks for bounces and points, and draws the screen again. It runs at 60 frames per second.

`requirements.txt` installs `pygame-ce`, a maintained version of pygame that also works with the newest Python versions. The code still uses `import pygame`.

## License

MIT, see [LICENSE](LICENSE).
