# Project Documentation


## Requirements Outline

### Defining the Purpose


**The Need**


When playing long strategic board games, players can sometimes take too long on their turns, which slows down the pace and make other players feel annoyed and making the game less exciting. It can also feel awkward to constantly remind freinds or family to hurry up.


**Proposed Soloution**


I will design an automated turn timer using Raspberry Pi PICO to keep the game moving fairly. The device will use a button to start and reset the timer, a series of LEDs (green, yellow, and red) to visually show how much time is left, and a buzzer that sounds when a player's turn is completely over.


### Identify Key Actions


**Microcontroller Actions**
 - Input Detection: The microcontroller detects a physical button press to signal the start or end of a player's turn
 - Event Trigger(Internal): The system resets the interanl timer to zero and begins counting seconds when button is pressed
 - Output(Visual): The microcontroller sends a high signal to the Green LED to turn it on while the timer is between 0 and 59 seconds.
 - Output(Visual Transition): Exactly at 60 seconds, the microcontroller turns off the Green LED and triggers the yellow LED to turn on as a warning
 - Output(Audio/Visual Alert): At 120 seconds, the microcontroller turns on the Red LED and triggers the buzzer to sound continuosly until the button is pressed again


 ### Functional Requirements
 
- Button Input (Reset): When the reset button is pressed, the system must immediately reset the internal timer to 0 seconds and let out a 0.5 second buzzer beep to show that the button has been pressed 


- LED Output (Active/Green): The Green LED must remain continuously lit while the internal timer is between 0 and 59 seconds to show the normal turn time.
- LED Output (Warning/Yellow): The Yellow LED must light up (and the Green LED must turn off) exactly when the timer reaches 60 seconds to indicate the turn is nearing its time limit.
- LED and Buzzer Output (Time Up/Red): If the timer reaches 120 seconds, the Red LED must light up and the buzzer must ring continuously until the reset button is pressed by the next player.
- Button Input (Idle State): If the reset button is held down for 3 seconds, all LEDs and the buzzer must turn off, pausing the system until the button is pressed again.




### Test Cases


| Test Case | Input     | Expected Output   |
|---------- |---------- |----------------   |
|    Start/Reset Turn       |    User presses the reset button       | Buzzer lets off  a short high-pitched beep (0.5 secs). Green LED turns on. Yellow and Red LEDS turn off. Timer resets to 0            |
|      Warning State     |   Internal Timer reaches 60 seconds        |    Green LED turns off. Yellow LED turns on to indicate time is running out               |
|Time up State          |    Internal timer reaches 120 seconds    |  Yell LED turns off. Red LED turns on. Buzzer plays a continous low tone until the reset button is pressed
 Idle/Off State                |User holds the reset button for 3 seconds | All LEDs turn off. The system pauses until the button is pressed again.


### Non Functional Requirements
- Response Time: The microcontroller must register a button press and trigger the corresponding LED or buzzer state change within 0.1 seconds so that players do not mistakenly press the button twice
- Accuracy: The internal timer must track the passing seconds precisely, maintaining a margiin of error of no more than 1 secon dover the full 120 second turn scycle
- Efficiency: The system code must be optimised to enter a low-power "idle" state when the timer is paused, ensuring that a standard portable battery pack can power the device continuosly for at least a 3 hour game session.
 
 ---

## Algorithms
### Algorithm 1 – Main Routine 'Main'**


**Psuedocode**

![alt text](image.png)

**Flowchart**

![alt text](image-1.png)

### Algorithm 2 - Subroutine 'CheckResetButton'

**Psuedocode**

![alt text](image-2.png)

**Flowchart**

![alt text](image-4.png)

### Algorithm 3 – Subroutine 'UpdateOutput'

**Psuedocode** 

![alt text](image-5.png)

**Flowchart**

![alt text](image-6.png)



---
## Development and Integration

 1st coding draft



## Testing and Debugging

### Test Case

#### **Test Case 1 - Start/Reset Turn**

Input:
-  User presses the start/reset button

Process : 
- Start button : The Rasberry Pi Pico senses the button press, and lets off a beep for 0.5 seconds to signal the start of a turn. The program turns on the Green LED only.
- Reset button : The Rasberry Pi Pico detects the button press, resets the timer to 0 seconds and starts the turn. The program turns the Green LED on and turns the Yellow and Red LEDs off. The buzzer produces a short 0.5 seccond beep to confirm the button press.

Output: 
- Green LED on
- Yellow LED off
- Red LED off 
- 0.5 second buzzer beep.

Improvements made:
-  To begin with, I stuggled with connecting the LEDs wiring on the breadboard. This was because I did not understand how the breadboard worked, particularly how the rows and columns were connected. Additionally, I did not know how the GP pins of the Rasberry Pi Pico worked and how to wire the wires, resistors and the LEDs properly. This was sorted out after I searched for information regarding thhe way connections work by watching some Youtube videos. I also managed to locate the diagram that showed how each pin is labled and the locations of the GND pins. This diagram was super helpful during the process of wiring. 

Evaluation : 
- Overall, at the beginning, understanding the LED pins, GND and how the breadboard worked was difficult. The wiring also looked confusing and complicated at first because there were so many different wires, pins and connections. However, after researching and practising with the wiring, I started to understand how everything connected together. In the end, it became wuite simple, easy and fun to work with.

#### **Test Case 2 - Warning State**

Input: 
- The internal timer reaches 60 seconds

Process: 
- When the timer reaches 60 seconds, it turns Green LED off and turns the yellow LED on.

Output: 
- Green LED off 
- Yellow LED on

Improvements made: 
- I had to make sure that the program was changing the LED state at 60 seconds rather than adter 60 seconds was completed. I modified the timer conditions such that 0-59 seconds activate the green LED and 60-119 seconds activate the yellow LED. The program changed the state of the LED at exactly 60 seconds and not after 60 seconds. I changed the timer condition in such a way LED turns on Green for 0-59 seconds and the Yellow LED for 60-119.

Evaluation: 
- The test was successful as the Green LED turned off and the Yellow LED turned on after 60 seconds of timer clock. I verified during test runs that the LEDs did not overlap or stay in the wrong state. One challenge was to ensure that the timer conditions did not accidently skip the 60 second transition. The repeated use of delays is not entirely accurate. More accurate functions can be introduced to imporve the program further.

#### **Test Case 3 - Time up State**

Input:
-  The internal timer reaches 120 seconds.

Process: 
- The program detects that the timer has reached 120 seconds, turns the Yellow LED off, turns the Red LED on and activates the buzzer continuously. The buzzer continues until the reset button is pressed.

Output: 
- Yellow LED off
- Red LED on 
- Continuous buzzer sound.

Improvements made:
-  I changed the output conditions so that the Red LED and buzzer activates when the timer reaches 120 seconds. I also ensured that the buzzer contrinues to stay on rather than only sound short once. The reset button therefore swicthes off the buzzer and begins the next round. 

Evaluation: 
- This test was successful as the Red LED light and constant buzzer were triggered after the completion of 120 seconds of a turn. I then tested for the reset button functionality to ensure that the buzzer stops and the system starts a new turn from the beginning. They key ssue with this test is making sure that the buzzer keeps working continously without affecting other aspects of the program which should detect the reset button. The installation of the button was also simple like the LEDs. All I had to do was connect one wire to a GP Pin and another wire to a GND pin. I also made sure to add a resistor to keep the power from overflowing. 

#### **Test Case 4 - Idle/Off State**

Input: 
- User hold the reset button for 3 seconds

Process:
-  The program detects that the button has remained pressed for 3 seconds. It turns all LEDs and the buzzer off and pauses the timer. They system remains paused until the button is pressed again.

Output: 
- Green LED off
- Yellow LED off
- Red LED off 
- Buzzer off. 
- Timer remains paused.

Improvements made:
-  I have also implemented an additional check to determine the duration of the button press. If the duration of the press is shorter than 3 seconds, then it begins or restarts a turn. Otherwise, it initiates the idle state mode. Additionally, I have implemented the functionality that prevents the timer from counting when the system is paused. One challenge that I had while coding was attempting to get the buzzer working since I did not have any experince with programming it. In order to solve this, I did some research and asked some questions to Ai so that I could learn about how to use the buzzer on the Rasberry Pi Pico. I found out about how to make use of PWN for the buzzer, how frequency changes give rise to tones. Once I had this knowledge, I was able get the buzzer working. 

Evaluation: 
- This test was successful since pressing the button for 3 seconds allowed switching the system to idle state, therefore turning off all outputs. However, I needed to test various lengths of button holding time to ensure that pressing the button for the usual duration would not be mistakenly interpreted as 3 seconds. 

External Support: I used online sources and AI to help me understand how PWN works with a speaker on the Rasberry Pi Pico. I specifically used this support to understand PWM, freq and duty . I then applied this knowledge to my program.

--- 
## Evaluation 

### Peer Evaluation: PMI

Peer Evaluation 1

P: I really like how it triggers multiple senses and really grabs the user's attention. It adresses the need effectively as whenever the timer goes off, the users will get a reminder for how long they are taking to make their move. It keeps the game moving at a steady pace.

M: I would say that this system was a bit hard to navigate around and figure out how it actually worked. It was a bit hard to see the LEDs through all the wires. The sensor was also a bit quiet and was hard to hear.

I: I was intrigued by the different components of this system as Sarah utilised them very well. I really liked the different coloured LED corresponding to the different time limits. Overall, it was a very engaging system.




Peer Evaluation 2 




### Final Evaluation Questions 
 
 **Q1) Final Test in Relation to Functional Criteria**

 **Q2) Final Test in Relation Non-Functional Criteria**

 **Q3) Final Performance in Relation to the Identified Need**

 I was able to solve the issue related to the identified need of reducing the time that players would spend completing their turns. The time clock allows each player to be provided with a certain period of time to complete their actions. This way, a player won't spend to long on their turn and will be able to keep the game going without having to constantly encourage their freinds or family to move faster. In addition, the game becomes more interesting as people have to think and make decisions within the time limit. Therefore, my final product successfully resolves the indentified problem.

 **Q4) Project in Relation to Project Management**

In my opinion, I think my project management was not excellent but also not poor either. I fell behind in completing the algorithm section, leaving me with less time to deal with the later sections of my project. Additionally, I also started to become too relaxed and lazy from the beginning, meaning that I would have to put in extra effort when doing the later sections of the project. However, despite all that, I was able to catch up and successfully complete the major sections of my project. Being behind added stress to the project and also increased efficiency when carrying out my tasks. One positive thing is that I realised I was behind and managed to adjust my time to accomplish my tasks.
 

**Q5) Project in Relation to Peer Feedback**


**Q6) Future Improvements you could make to your Final Product**

hfsdjkjdsfsdkhdfk





