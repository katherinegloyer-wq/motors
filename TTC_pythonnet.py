"""
TTC_pythonnet Example
Date of Creation(YYYY-MM-DD): 2025-04-28
Date of Last Modification on Github: 2025-04-28
Python Version Used: python 3.11
Kinesis Version Tested: 1.14.52
 
to do list: 
add stop button? how would this even work? 
set velocity and acceleration parameters in the motor configuration section
add % completion print / estimated time to completion 
start with homing 
add softare limits to how far the motors can go in each direction--> force stop 
what is error handling strategy? do i need it? 




"""
import time
import clr


# Add References to .NET libraries
clr.AddReference(r"C:\Program Files\Thorlabs\Kinesis\Thorlabs.MotionControl.DeviceManagerCLI.dll")
clr.AddReference(r"C:\Program Files\Thorlabs\Kinesis\Thorlabs.MotionControl.TCube.DCServoCLI.dll")
clr.AddReference(r"C:\Program Files\Thorlabs\Kinesis\Thorlabs.MotionControl.GenericMotorCLI.dll")


#these are a mess - the * catches all and my specific imports are mostly redndant, but some of them aren't and i'm not sure which so i can't delete any yet 
from Thorlabs.MotionControl.DeviceManagerCLI import *
from Thorlabs.MotionControl.TCube.DCServoCLI import *
from Thorlabs.MotionControl.DeviceManagerCLI import DeviceManagerCLI
from Thorlabs.MotionControl.GenericMotorCLI.AdvancedMotor import DCMotorSettings
from Thorlabs.MotionControl.TCube.DCServoCLI import TCubeDCServo
from Thorlabs.MotionControl.GenericMotorCLI.Settings import (
    MotorConfiguration,
    PhysicalSettings,
    MotorDeviceSettings,
    JogSettings
)
from Thorlabs.MotionControl.GenericMotorCLI import (
    MotorDirection
)

from System import Decimal  # necessary for real world units

def main():
    """The main entry point for the application"""

    # Uncomment this line if you are using a simulated device
    SimulationManager.Instance.InitializeSimulations()

    try:
        print("time is", time.time(),"AKA ", time.ctime(time.time()) , ", Building device list...") #so you can sync with sensor easier
        DeviceManagerCLI.BuildDeviceList()

        # create new device
        serial_no_x = "83813444"  # Replace this line with your device's serial number
        device_x = TCubeDCServo.CreateTCubeDCServo(serial_no_x)
        serial_no_y = "83813440"  # Replace this line with your device's serial number
        device_y = TCubeDCServo.CreateTCubeDCServo(serial_no_y)

        print("Connecting to devices...")
        # Connect
        device_x.Connect(serial_no_x)
        device_y.Connect(serial_no_y)
        time.sleep(0.25)  # wait statements are important to allow settings to be sent to the device
        device_x.WaitForSettingsInitialized(5000)
        device_y.WaitForSettingsInitialized(5000)

        if device_x.isHomed==False: 
            device_x.home

        # Get Device Information and display description
        device_info_x = device_x.GetDeviceInfo()
        print("Connected to device X:", device_info_x.Description)
        device_info_y = device_y.GetDeviceInfo()
        print("Connected to device Y:", device_info_y.Description)

        #begin motor configuration
        motorConfiguration_X = device_x.LoadMotorConfiguration(serial_no_x)
        #motorConfiguration_X.UpdateCurrentConfiguration() #this will undo all prior cusomizaions to the motor configuration and load the default settings for the device. This is important to ensure that we are starting with a known configuration state. If you want to preserve any prior customizations, do not call this method and be sure to call GetSettings before making any changes to ensure you are working with the current configuration of the device.
        s_x = DCMotorSettings.GetSettings(motorConfiguration_X) #makes a copy of the settings that we can edit without affecting the device until we call SetSettings
        motorConfiguration_Y = device_y.LoadMotorConfiguration(serial_no_y)
        #motorConfiguration_Y.UpdateCurrentConfiguration()       
        s_y = DCMotorSettings.GetSettings(motorConfiguration_Y) #makes a copy of the settings that we can edit without affecting the device until we call SetSettings

        #MTS25/M-Z8 motor parameters: x axis 
        s_x.ThorlabsMotorPhysical.GearboxRatio = Decimal(67) #67
        s_x.ThorlabsMotorPhysical.Pitch = Decimal(1) #1
        s_x.ThorlabsMotorPhysical.StepsPerRev = Decimal(512) #512

        
        #Get the jog settings parameters from the main settings block


        # Update the device with the modified settings
        device_x.SetSettings(s_x, True, False) #pushes the settings to the device and saves them to the device's non-volatile memory. 
        time.sleep(0.25)


        #MTS25/M motor parameters 
        s_y.ThorlabsMotorPhysical.GearboxRatio = Decimal(256) #for 
        s_y.ThorlabsMotorPhysical.Pitch = Decimal(.5) #1
        s_y.ThorlabsMotorPhysical.StepsPerRev = Decimal(48) #512
        device_y.SetSettings(s_y, True, False) #uncomment once we have all three set up 
        time.sleep(0.25)
        #[deviceZ].SetSettings(s, True, True)

        time.sleep(0.25)
        #done with motor configuration

        #velociy and acceleraion software caps--these can go up to like 2.5 and 4.5 (different for the x and y axis--double check before changing) 
        #but to be safe i'm forcing them lower to be nicer to the motors
        #idk if making them slower will actually make them last longer but it seems like it couldn't hurt and might help so here we are.
        device_x.SetVelocityParams(Decimal(1), Decimal(1)) #maxVelocity, maxAcceleration 
        device_y.SetVelocityParams(Decimal(1), Decimal(1)) #maxVelocity, maxAcceleration


        #check motor configuration
        '''motorConfiguration = device.LoadMotorConfiguration(serial_no)
        m = DCMotorSettings.GetSettings(motorConfiguration) #makes a copy of the settings that we can edit without affecting the device until we call SetSettings
        print("Gearbox Ratio:", m.ThorlabsMotorPhysical.GearboxRatio)
        print("Pitch:", m.ThorlabsMotorPhysical.Pitch)
        print("Steps per Rev:", m.ThorlabsMotorPhysical.StepsPerRev)'''

        
        # Start polling and enable
        device_x.StartPolling(250)  #250ms polling rate
        device_y.StartPolling(250)  #250ms polling rate
        time.sleep(0.25)
        device_x.EnableDevice()
        device_y.EnableDevice()
        time.sleep(0.25)  # Wait for device to enable

        def wait_until_not_moving(dev, timeout_s=30):
            t0 = time.time()
            while True:
                st = dev.Status
                if not st.IsMoving:
                    return
                if time.time() - t0 > timeout_s:
                    raise TimeoutError("Still moving after timeout.")
                time.sleep(0.05)


        #increment/decrements: reads position, moves relative, waits 1 sec, reads position, waits 1 sec. 
        def increment(axisDevice, stepSize):
            time.sleep(0.25)
            wait_until_not_moving(device_x)
            wait_until_not_moving(device_y)
            print("leaving time, x, y: (", str(time.time()), ", ", str(device_x.DevicePosition), ", ", str(device_y.DevicePosition), ")")
            axisDevice.MoveRelative(MotorDirection.Forward, stepSize, 0) 
            wait_until_not_moving(device_x)
            wait_until_not_moving(device_y)
            time.sleep(2)
            print("arrived time, x, y: (", str(time.time()), ", ", str(device_x.DevicePosition), ", ", str(device_y.DevicePosition), ")")
            time.sleep(2)
        def decrement(axisDevice, stepSize):
            time.sleep(0.25)
            wait_until_not_moving(device_x)
            wait_until_not_moving(device_y)
            print("leaving time, x, y: (", str(time.time()), ", ", str(device_x.DevicePosition), ", ", str(device_y.DevicePosition), ")")
            axisDevice.MoveRelative(MotorDirection.Backward, stepSize, 0) 
            wait_until_not_moving(device_x)
            wait_until_not_moving(device_y)
            time.sleep(2) #if you don't wait long enough, the position won't update fast enough 
            print("arrived time, x, y: (", str(time.time()), ", ", str(device_x.DevicePosition), ", ", str(device_y.DevicePosition), ")")
            time.sleep(2)

        #insert increment and decrement functions for x and y axes here 

        #NOW BEGINS THE SEQUENCES!!!!!!! set the distances here. 
        total_x_movement= Decimal(2) #SET TO TOTAL DISTANCE YOU WANT TO MOVE IN THE X DIRECTION
        total_y_movement= Decimal(2) #SET THIS TO THE TOTAL DISTANCE YOU want to move in the Y DIRECTION
        #total_z_movement= 5 not in use because we don't have a z axis motor in this example but you could easily add one following the same pattern as x and y

        step_size_x = Decimal(.5)  # Define the step size for X-axis movement (1 mm in this case) 
        #total_x rounded down til total_x / step_size_x is an integer
        step_size_y = Decimal(.5)  # Define the step size for Y-axis movement (1 mm in this case) 
        #total_y will be rounded down til total_y / step_size_y is an integer
        #step_size_z = Decimal(1)  # Define the step size for Z-axis movement (1 mm in this case)

        steps_x = total_x_movement / step_size_x
        steps_y = total_y_movement / step_size_y

        #counters that the for loop will use!! these should be zero at the start of the sequence
        x_steps_moved = Decimal(0) #this won't actually be the number of steps x has moved--it'll go up and down as we sweep back and forth 
        y_steps_moved = Decimal(0)

        pause_function=input("hit enter to begin")

        while y_steps_moved < steps_y:
            while x_steps_moved < steps_x: #go to furthest x position
                increment(device_x, step_size_x)
                x_steps_moved += Decimal(1)
            if y_steps_moved < steps_y:   
                increment(device_y, step_size_y) #move up one y
                y_steps_moved += Decimal(1)
                while x_steps_moved > Decimal(0): #go back to x=0
                    decrement(device_x, step_size_x)
                    x_steps_moved -= Decimal(1)
            if y_steps_moved < steps_y:
                increment(device_y, step_size_y)#go up another y
                y_steps_moved += Decimal(1)



        # Stop Polling and Disconnect'''
        device_x.StopPolling()
        device_x.Disconnect()
        device_y.StopPolling()
        device_y.Disconnect()
    except Exception as e:
        print(e)

    # Uncomment this line if you are using Simulations
    SimulationManager.Instance.UninitializeSimulations()
    ...


if __name__ == "__main__":
    main()