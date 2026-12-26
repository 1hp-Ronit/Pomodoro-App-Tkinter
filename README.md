# Pomodoro App (Tkinter)

A Pomodoro timer in one Tkinter window: a tomato, a countdown, Start and Reset buttons, and a row of checkmarks that counts finished work sessions. Every eighth session is a long break instead of a short one.

```bash
python3 main.py
```

`main.py` is the whole app and `tomato.png` is the image it loads, so run it from this folder. Standard library only - Tkinter ships with CPython, though on Linux you may need `python3-tk`.

The three interval constants at the top are set to 0.1 minutes, i.e. six seconds, so a full work/break cycle can be watched in under a minute. Set `WORK_MIN`, `SHORT_BREAK_MIN` and `LONG_BREAK_MIN` to 25, 5 and 20 for real use.
