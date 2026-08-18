# Project Documentation


## Defining the Purpose


The Need


When playing long strategic board games, players can sometimes take too long on their turns, which slows down the pace and make other players feel annoyed and making the game less exciting. It can also feel awkward to constantly remind freinds or family to hurry up.


Proposed Soloution


I will design an automated turn timer using Raspberry Pi PICO to keep the game moving fairly. The device will use a button to start and reset the timer, a series of LEDs (green, yellow, and red) to visually show how much time is left, and a buzzer that sounds when a player's turn is completely over.


Identify Key Actions


Microcontroller Actions
 - Input Detection: The microcontroller detects a physical button press to signal the start or end of a player's turn
 - Event Trigger(Internal): The system resets the interanl timer to zero and begins counting seconds when button is pressed
 - Output(Visual): The microcontroller sends a high signal to the Green LED to turn it on while the timer is between 0 and 59 seconds.
 - Output(Visual Transition): Exactly at 60 seconds, the microcontroller turns off the Green LED and triggers the yellow LED to turn on as a warning
 - Output(Audio/Visual Alert): At 120 seconds, the microcontroller turns on the Red LED and triggers the buzzer to sound continuosly until the button is pressed again


 Functional Requirements
 
- Button Input (Reset): When the reset button is pressed, the system must immediately reset the internal timer to 0 seconds and emit a brief (0.5-second) buzzer beep to acknowledge the input.


- LED Output (Active/Green): The Green LED must remain continuously lit while the internal timer is between 0 and 59 seconds to indicate normal turn time.
- LED Output (Warning/Yellow): The Yellow LED must light up (and the Green LED must turn off) exactly when the timer reaches 60 seconds to indicate the turn is nearing its time limit.
- LED and Buzzer Output (Time Up/Red): If the timer reaches 120 seconds, the Red LED must light up and the buzzer must ring continuously until the reset button is pressed by the next player.
- Button Input (Idle State): If the reset button is held down for 3 seconds, all LEDs and the buzzer must turn off, pausing the system until the button is pressed again.




Test Cases


| Test Case | Input     | Expected Output   |
|---------- |---------- |----------------   |
|    Start/Reset Turn       |    User presses the reset button       | Buzzer lets off  a short high-pitched beep (0.5 secs). Green LED turns on. Yellow and Red LEDS turn off. Timer resets to 0            |
|      Warning State     |   Internal Timer reaches 60 seconds        |    Green LED turns off. Yellow LED turns on to indicate time is running out               |
|Time up State          |    Internal timer reaches 120 seconds    |  Yell LED turns off. Red LED turns on. Buzzer plays a continous low tone until the reset button is pressed
 Idle/Off State                |User holds the reset button for 3 seconds | All LEDs turn off. The system pauses until the button is pressed again.


Non Functional Requirements
- Response Time: The microcontroller must register a button press and trigger the corresponding LED or buzzer state change within 0.1 seconds so that players do not mistakenly press the button twice
- Accuracy: The internal timer must track the passing seconds precisely, maintaining a margiin of error of no more than 1 secon dover the full 120 second turn scycle
- Efficiency: The system code must be optimised to enter a low-power "idle" state when the timer is paused, ensuring that a standard portable battery pack can power the device continuosly for at least a 3 hour game session.
 
 ---
## Algorithms
Algorithm 1 – Main Routine 'Main'


Psuedocode

![alt text](image.png)

Flowchart

![alt text](image-1.png)

Algorithm 2 - Subroutine 'CheckResetButton'

Psuedocode

![alt text](image-2.png)

Flowchart

![alt text](image-4.png)

Algorithm 3 – Subroutine 'UpdateOutput'

Psuedocode 

![alt text](image-5.png)

Flowchart

![alt text](image-6.png)



---
## Development and Integration

 Decomposition

Briefly explain how you broke your program into separate functions/modules and what each function does.

 Development

Briefly explain how you created and tested your functions. Mention any important problems you encountered and how you solved them.

 Integration

Briefly explain how you combined your functions into the main program and tested that they worked together correctly.

```Python 

#Enter code here
jfdlafjdlajfaldfjalfja
 ```. 


