# Raspberry Pi Pico reaction timer

Press and release a button to arm the timer. Wait for the onboard LED, then press again. The MicroPython serial console reports your reaction time in milliseconds, a false start or a timeout.

## Hardware and setup

Use a Raspberry Pi Pico with MicroPython and a normally open pushbutton. With the board disconnected, wire the switch between GP15 and GND. The firmware enables the internal pull-up, so pressing the button reads low.

Copy [reaction.py](reaction.py) and [main.py](main.py) to the board root and run main.py with the serial console open. Back up any existing main.py before replacing it.

## How timing works

The firmware waits for 30 consecutive released samples before starting a round. A random delay of 1,000 to 3,047 ms keeps the cue unpredictable for the player. A press sampled before the LED turns on counts as a false start. Timing starts at the poll that triggers the LED, so an overshoot of the requested delay does not inflate the score.

The loop uses ticks_diff to handle counter wraparound. Polling and LED update latency limit accuracy. The first detected press ends the round, and a stable release is required before rearming.

## Test without a board

Run `python test_reaction.py` with Python 3. The [tests](test_reaction.py) cover early presses, delayed cue delivery, result retention and a five-second timeout. The timing logic passed host tests. GPIO and LED operation still need a physical board check.
