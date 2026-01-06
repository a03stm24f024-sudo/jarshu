def RightMotor(speed: number):
    pins.digital_write_pin(DigitalPin.P14, 1)
    if speed < 0:
        pins.digital_write_pin(DigitalPin.P13, 0)
        pins.digital_write_pin(DigitalPin.P12, 1)
    else:
        pins.digital_write_pin(DigitalPin.P13, 1)
        pins.digital_write_pin(DigitalPin.P12, 0)
    pins.analog_write_pin(AnalogPin.P1, abs(speed))

def on_button_pressed_a():
    RightMotor(500)
    LeftMotor(500)
    basic.pause(1000)
    RightMotor(-500)
    LeftMotor(-500)
    basic.pause(1000)
    StopAllMotors()
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_button_pressed_b():
    RightMotor(-500)
    LeftMotor(500)
    basic.pause(1000)
    RightMotor(500)
    LeftMotor(-500)
    basic.pause(1000)
    StopAllMotors()
input.on_button_pressed(Button.B, on_button_pressed_b)

def LeftMotor(speed2: number):
    pins.digital_write_pin(DigitalPin.P14, 1)
    if speed2 < 0:
        pins.digital_write_pin(DigitalPin.P15, 0)
        pins.digital_write_pin(DigitalPin.P16, 1)
    else:
        pins.digital_write_pin(DigitalPin.P15, 1)
        pins.digital_write_pin(DigitalPin.P16, 0)
    pins.analog_write_pin(AnalogPin.P2, abs(speed2))
def StopAllMotors():
    pins.digital_write_pin(DigitalPin.P14, 0)
    pins.analog_write_pin(AnalogPin.P1, 0)
    pins.analog_write_pin(AnalogPin.P2, 0)
led.enable(False)
StopAllMotors()