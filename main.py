from machine import Pin
from time import ticks_ms, ticks_diff, sleep_ms
from random import getrandbits
from reaction import ReactionTimer

led = Pin("LED", Pin.OUT)
button = Pin(15, Pin.IN, Pin.PULL_UP)


def wait_for_release():
    stable = 0
    while stable < 30:
        stable = stable + 1 if button.value() else 0
        sleep_ms(1)


while True:
    led.off()
    print("Press and release to arm")
    while button.value():
        sleep_ms(1)
    wait_for_release()
    game = ReactionTimer(1000 + getrandbits(11))
    previous = ticks_ms()
    while game.result is None:
        now = ticks_ms()
        game.poll(ticks_diff(now, previous), not button.value())
        previous = now
        led.value(game.cue is not None)
        sleep_ms(1)
    led.off()
    print(game.result)
    wait_for_release()
