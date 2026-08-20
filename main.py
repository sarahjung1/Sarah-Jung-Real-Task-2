""" Pins used:
Button: GP0
Green LED: GP11
Yellow LED: GP12
Red LED: GP13
Speaker: GP14

AI and external Sources:
I used AI and online sites to help me figure out how the speaker PWM works such as the frequency. My Dad also assisted me throughout the coding process. He helped me solve problems I was stuck on and explained it to me after.
"""
import utime
from machine import PWM, Pin

# Setup the pins for LEDs and button
button = Pin(0, Pin.IN, Pin.PULL_DOWN)
green_led = Pin(11, Pin.OUT)
yellow_led = Pin(12, Pin.OUT)
red_led = Pin(13, Pin.OUT)

# Setup speaker using PWM
speaker = PWM(Pin(14))
speaker.duty_u16(0)  # Start with the speaker turned off

# Time settings in seconds
TIME_GREEN = 60 # Switches to yellow at 60 seconds
TIME_YELLOW = 120 # Switches to red at 120 seconds
TIME_RESET_HOLD = 3 # Hold for 3 seconds to turn off system

# Variables to store the game state and time
game_on = False
timer = 0


def update_output(timer_val):
    """Algorithm 3 Subroutine 3: Updates the lights and speaker based on time"""
    # Green light on for normal time 0-59 seconds
    if timer_val < TIME_GREEN:
        green_led.value(1)
        yellow_led.value(0)
        red_led.value(0)
        speaker.duty_u16(0)

    # Yellow light on for warning time 60-119 seconds
    elif timer_val < TIME_YELLOW:
        green_led.value(0)
        yellow_led.value(1)
        red_led.value(0)
        speaker.duty_u16(0)

    # Red light on and low sound plays when time is up when more than 120 seconds
    else:
        green_led.value(0)
        yellow_led.value(0)
        red_led.value(1)
        speaker.freq(500)
        speaker.duty_u16(32768)


def check_reset_button():
    """Algorithm 2 Subroutine 2 : checks if button is pressed or held"""
    global game_on, timer

    # If the button is pressed
    if button.value() == 1:
        held_time = 0

        #  Measure how long the button is held down
        while button.value() == 1:
            utime.sleep(0.1)
            held_time += 0.1

        # If button is held for more than 3 seconds, turn everything off
        if held_time >= TIME_RESET_HOLD:
            # Game is shut down and now in idle mode
            game_on = False
            timer = 0
            
            # All off all leds and speaker
            green_led.value(0)
            yellow_led.value(0)
            red_led.value(0)
            speaker.duty_u16(0)

        # Short press: reset timer for a new turn
        else:
            # Game just reset
            game_on = True
            timer = 0

            # plays a short high beep sound to confirm press
            speaker.freq(1000) # high beep sound
            speaker.duty_u16(32768) # turn sound on
            utime.sleep(0.5) # wait 0.5 seconds
            speaker.duty_u16(0) # turn sound off


def main():
    """Algorithm 1 Main program loop"""
    global game_on, timer
    ticks = 0

    while True:
        #Check if the button was pressed
        check_reset_button()
        #If game is runnning, start counting time
        if game_on:
            utime.sleep(0.1)
            ticks += 1

            # 10 ticks of 0.1 seconds is equal to 1 full second
            if ticks >= 10:
                ticks = 0
                timer += 1
                print("Timer:", timer, "seconds")

            # Update the outputs
            update_output(timer)
        else:
            #small wait when off so it doesn't run too fast
            utime.sleep(0.1)


# Start the program
if __name__ == "__main__":
    main()