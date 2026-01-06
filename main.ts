function RightMotor (speed: number) {
    pins.digitalWritePin(DigitalPin.P14, 1)
    if (speed < 0) {
        pins.digitalWritePin(DigitalPin.P13, 0)
        pins.digitalWritePin(DigitalPin.P12, 1)
    } else {
        pins.digitalWritePin(DigitalPin.P13, 1)
        pins.digitalWritePin(DigitalPin.P12, 0)
    }
    pins.analogWritePin(AnalogPin.P1, Math.abs(speed))
}
input.onButtonPressed(Button.A, function () {
    RightMotor(500)
    LeftMotor(500)
    basic.pause(1000)
    RightMotor(-500)
    LeftMotor(-500)
    basic.pause(1000)
})
input.onButtonPressed(Button.B, function () {
    RightMotor(-500)
    LeftMotor(500)
    basic.pause(1000)
    RightMotor(500)
    LeftMotor(-500)
    basic.pause(1000)
    StopAllMotors()
})
function LeftMotor (speed: number) {
    pins.digitalWritePin(DigitalPin.P14, 1)
    if (speed < 0) {
        pins.digitalWritePin(DigitalPin.P15, 0)
        pins.digitalWritePin(DigitalPin.P16, 1)
    } else {
        pins.digitalWritePin(DigitalPin.P15, 1)
        pins.digitalWritePin(DigitalPin.P16, 0)
    }
    pins.analogWritePin(AnalogPin.P2, Math.abs(speed))
}
function StopAllMotors () {
    pins.digitalWritePin(DigitalPin.P14, 0)
    pins.analogWritePin(AnalogPin.P1, 0)
    pins.analogWritePin(AnalogPin.P2, 0)
}
led.enable(false)
StopAllMotors()
