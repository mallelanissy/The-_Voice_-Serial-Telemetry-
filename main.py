import time
from machine import Pin

time.sleep(0.1) # Wait for USB to become ready
print("Booting Rasberry Pi Pico W...")

#Build-in LED (status indicator)
led = Pin("LED",Pin.OUT)

led_ext = Pin(2,Pin.OUT)

device_id = "PICO_W_001"

status = "SYSTEM_HEALTHY"

print(f"Intializing Telemetry for {device_id}...")
time.sleep(1)

print("System Started. Serial Telemetry Active.")
print("-"* 50)

#----------Main loop--------------#
while True:

    led.toggle()
    led_ext.toggle()

    timestamp_sec=time.ticks_ms()/1000

    #Create telemetry message (this is the "voice")
    telemetry_log = (f"ID: {device_id} | time: {timestamp_sec:.1f}s | Status: {status}")

    #Send telemetry via Serial (USB)
    print(telemetry_log)

    #Send telemetry every 1 second
    time.sleep(1)






