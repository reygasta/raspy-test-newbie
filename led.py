import RPi.GPIO as GPIO
import time

GPIO.setmode(GPIO.BCM)

LED_PIN = 17
GPIO.setup(LED_PIN, GPIO.OUT)

print("Tekan CTRL + C untuk berhenti")

try:
    while True:
        GPIO.output(LED_PIN, GPIO.HIGH)  
        time.sleep(0.2)                   
        GPIO.output(LED_PIN, GPIO.LOW)   
        time.sleep(0.2)                   
except KeyboardInterrupt:
    print("Program dihentikan")
finally:
    GPIO.cleanup()
