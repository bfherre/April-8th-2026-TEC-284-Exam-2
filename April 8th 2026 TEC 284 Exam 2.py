from gpiozero import LED, Button
import time


# setup

#buttons
button1 = Button(25)
button2 = Button(22)
button3 = Button(18)

#LEDs
rLed = LED(5)
gLed = LED(19)
bLed = LED(26)

while True: 

    # Button 1 controls Red 

    if button1.is_pressed: 
        rLed.on()
        print("Red turned on!")
    else: 
        rLed.off()
        
        
    # Button 2 Controls Green    
    if button2.is_pressed:
        gLed.on()
        print("Green turned on!")
    else:
        gLed.off()
    
    # Button 3 Controls Blue    
    if button3.is_pressed:
        bLed.on()
        print("Blue turned on!")
    else:
        bLed.off()
        
    time.sleep(1)
        
        
        
    























































