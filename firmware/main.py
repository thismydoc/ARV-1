import RPi.GPIO as GPIO
import time

GPIO.setmode(GPIO.BCM)
GPIO.setwarnings(False)

# Front Left
ENA = 18  
IN1 = 17  # Direction 1
IN2 = 27  # Direction 2

#ront Right
ENB = 13  
IN3 = 22
IN4 = 23

# Rear Left
ENC = 12  
IN5 = 5
IN6 = 6

# Rear Right
END = 19  
IN7 = 20
IN8 = 21

# mapping
motors = [
    {'name': 'Front Left',  'pwm_pin': ENA, 'in1': IN1, 'in2': IN2, 'pwm_obj': None},
    {'name': 'Front Right', 'pwm_pin': ENB, 'in1': IN3, 'in2': IN4, 'pwm_obj': None},
    {'name': 'Rear Left',   'pwm_pin': ENC, 'in1': IN5, 'in2': IN6, 'pwm_obj': None},
    {'name': 'Rear Right',  'pwm_pin': END, 'in1': IN7, 'in2': IN8, 'pwm_obj': None}
]

def setup_motors():
    """Initialization"""
    for motor in motors:
        GPIO.setup(motor['in1'], GPIO.OUT)
        GPIO.setup(motor['in2'], GPIO.OUT)
        GPIO.setup(motor['pwm_pin'], GPIO.OUT)
        
        # Initialize PWM (1000Hz frequency)
        motor['pwm_obj'] = GPIO.PWM(motor['pwm_pin'], 1000)
        motor['pwm_obj'].start(50)  # Start at 50% speed

def motor_control(motor_num, direction, speed=50):

    motor = motors[motor_num]
    motor['pwm_obj'].ChangeDutyCycle(speed)
    
    if direction == 'forward':
        GPIO.output(motor['in1'], GPIO.HIGH)
        GPIO.output(motor['in2'], GPIO.LOW)

    elif direction == 'backward':
        GPIO.output(motor['in1'], GPIO.LOW)
        GPIO.output(motor['in2'], GPIO.HIGH)

    else:  # stop
        GPIO.output(motor['in1'], GPIO.LOW)
        GPIO.output(motor['in2'], GPIO.LOW)


def test_sequence():

    
    # Test each motor
    for i, motor in enumerate(motors):
       
        motor_control(i, 'forward', 75)
        time.sleep(2)
        motor_control(i, 'backward', 50)
        time.sleep(2)
        motor_control(i, 'stop')
        time.sleep(1)
    
    # Test all motors together
    print("\nAll Motors ")
    for i in range(len(motors)):
        motor_control(i, 'forward', 60)
    time.sleep(3)
    
    for i in range(len(motors)):
        motor_control(i, 'stop')



try:
    setup_motors()
    test_sequence()
    
except KeyboardInterrupt:

finally:

    for motor in motors:
        motor['pwm_obj'].stop()
    GPIO.cleanup()

