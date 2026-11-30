"""
[Project Name] – main program
Runs automatically when the board boots.

Program flow:
    IDLE -> COUNTDOWN -> PLAYING -> GAME_OVER -> IDLE
"""
import time
from machine import Pin
import config

# --- States -------------------------------------------------------------
IDLE, COUNTDOWN, PLAYING, GAME_OVER = range(4)

# --- Hardware setup -----------------------------------------------------
start_button = Pin(config.BUTTON_PIN, Pin.IN, Pin.PULL_UP)  # pressed = 0
status_led = Pin(config.LED_PIN, Pin.OUT)

state = IDLE
round_start = 0


def button_pressed():
    """Return True when the start button is pressed (simple debounce)."""
    if start_button.value() == 0:
        time.sleep_ms(30)
        return start_button.value() == 0
    return False


while True:
    if state == IDLE:
        status_led.value(1)
        if button_pressed():
            state = COUNTDOWN

    elif state == COUNTDOWN:
        for _ in range(3):
            status_led.toggle()
            time.sleep(1)
        round_start = time.ticks_ms()
        state = PLAYING

    elif state == PLAYING:
        # TODO: read sensors, update score, give feedback
        if time.ticks_diff(time.ticks_ms(), round_start) > config.ROUND_TIME * 1000:
            state = GAME_OVER

    elif state == GAME_OVER:
        status_led.value(0)
        # TODO: show score
        if button_pressed():
            state = IDLE

    time.sleep_ms(10)
