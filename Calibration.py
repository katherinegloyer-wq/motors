"""
Thorlabs TCubeDCServo - Settings Restore Script
Date of Creation: 2025-03-04

Connects to both X and Y axis devices and restores all settings to the
known-good values captured by the settings inspector on 2025-03-04.

X Axis (MTS25/M-Z8)  Serial: 83813444
Y Axis (MTS25/M)     Serial: 83813440
"""

import time
import clr

# Add References to .NET libraries
clr.AddReference(r"C:\Program Files\Thorlabs\Kinesis\Thorlabs.MotionControl.DeviceManagerCLI.dll")
clr.AddReference(r"C:\Program Files\Thorlabs\Kinesis\Thorlabs.MotionControl.TCube.DCServoCLI.dll")
clr.AddReference(r"C:\Program Files\Thorlabs\Kinesis\Thorlabs.MotionControl.GenericMotorCLI.dll")

from Thorlabs.MotionControl.DeviceManagerCLI import *
from Thorlabs.MotionControl.TCube.DCServoCLI import *
from Thorlabs.MotionControl.DeviceManagerCLI import DeviceManagerCLI
from Thorlabs.MotionControl.GenericMotorCLI.AdvancedMotor import DCMotorSettings
from Thorlabs.MotionControl.TCube.DCServoCLI import TCubeDCServo
from Thorlabs.MotionControl.GenericMotorCLI.Settings import (
    MotorConfiguration,
    PhysicalSettings,
    MotorDeviceSettings,
    JogSettings,

)
# HomeDirection, HomeLimSwitches, LimitSwitchAction, ButtonModes, JogModes, StopModes
# are caught by the GenericMotorCLI wildcard import above
from Thorlabs.MotionControl.GenericMotorCLI.Settings import HomeSettings, LimitSettings, ButtonSettings
from Thorlabs.MotionControl.GenericMotorCLI.ControlParameters import JogParametersBase
from System import Decimal


def restore_x_axis(s):
    """Restore all settings for X Axis (MTS25/M-Z8, Serial: 83813444)."""
    print("\n  Restoring X Axis settings...")

    # --- Stage/Axis Tab ---
    s.Physical.MinPosUnit                = Decimal(0)
    s.Physical.MaxPosUnit                = Decimal(25)
    
    s.ThorlabsMotorPhysical.Pitch        = Decimal(1)
    s.ThorlabsMotorPhysical.StepsPerRev  = Decimal(512)
    s.ThorlabsMotorPhysical.GearboxRatio = Decimal(67)

    s.Home.HomeDir         = HomeSettings.HomeDirection(2)    # CounterClockwise
    s.Home.HomeLimitSwitch = HomeSettings.HomeLimSwitches(1)  # value confirmed from device dump
    s.Home.HomeZeroOffset  = Decimal(1)
    s.Home.HomeVel         = Decimal(1) 

    s.Limit.CCWHardLimit   = LimitSettings.LimitSwitchAction(2)  # Make
    s.Limit.CWHardLimit    = LimitSettings.LimitSwitchAction(2)  # Make
    
    s.Limit.CCWSoftLimitUnit = Decimal(171.52)
    s.Limit.CWSoftLimitUnit  = Decimal(514.56)

    # --- Moves/Jogs Tab ---
    s.Physical.MaxVelUnit  = Decimal(2)
    s.Physical.MaxAccnUnit = Decimal(4)
    
    s.Jog.JogMaxVel        = Decimal(0.5)
    s.Jog.JogAccn          = Decimal(0.5)
    s.Jog.JogMode          = JogParametersBase.JogModes(2)      # SingleStep
    s.Jog.JogStopMode      = JogParametersBase.StopModes(2)     # Profiled
    s.Jog.JogStepSize      = Decimal(0.5)

    s.Misc.BacklashDistUnit = Decimal(0.05)

    # --- Advanced Tab ---
    s.Button.ButtonMode     = ButtonSettings.ButtonModes(1)  # Jog
    s.Button.ButtonPosUnit1 = Decimal(171.52)
    s.Button.ButtonPosUnit2 = Decimal(857.6)

    s.Potentiometer.Positions[0]    = 20
    s.Potentiometer.VelocityUnit[0] = Decimal(0.5)
    s.Potentiometer.Positions[1]    = 50
    s.Potentiometer.VelocityUnit[1] = Decimal(1)
    s.Potentiometer.Positions[2]    = 80
    s.Potentiometer.VelocityUnit[2] = Decimal(1.5)
    s.Potentiometer.Positions[3]    = 100
    s.Potentiometer.VelocityUnit[3] = Decimal(2)

    print("  X Axis settings applied to settings object.")


def restore_y_axis(s):
    """Restore all settings for Y Axis (MTS25/M, Serial: 83813440)."""
    print("\n  Restoring Y Axis settings...")

    # --- Stage/Axis Tab ---
    s.Physical.MinPosUnit                = Decimal(0)
    s.Physical.MaxPosUnit                = Decimal(25)
    
    s.ThorlabsMotorPhysical.Pitch        = Decimal(0.5)
    s.ThorlabsMotorPhysical.StepsPerRev  = Decimal(48)
    s.ThorlabsMotorPhysical.GearboxRatio = Decimal(256)
    
    s.Home.HomeDir         = HomeSettings.HomeDirection(2)    # CounterClockwise
    s.Home.HomeLimitSwitch = HomeSettings.HomeLimSwitches(1)  # value confirmed from device dump
    s.Home.HomeZeroOffset  = Decimal(1)
    s.Home.HomeVel         = Decimal(1)
    
    s.Limit.CCWHardLimit   = LimitSettings.LimitSwitchAction(2)  # Make
    s.Limit.CWHardLimit    = LimitSettings.LimitSwitchAction(2)  # Make

    s.Limit.CCWSoftLimitUnit = Decimal(10620.52)
    s.Limit.CWSoftLimitUnit  = Decimal(31861.555)

    # --- Moves/Jogs Tab ---
    s.Physical.MaxVelUnit  = Decimal(3)
    s.Physical.MaxAccnUnit = Decimal(4.5)

    s.Jog.JogMaxVel        = Decimal(1)
    s.Jog.JogAccn          = Decimal(1)
    s.Jog.JogMode          = JogParametersBase.JogModes(2)      # SingleStep
    s.Jog.JogStopMode      = JogParametersBase.StopModes(2)     # Profiled
    s.Jog.JogStepSize      = Decimal(0.5)

    s.Misc.BacklashDistUnit = Decimal(0.05)
    print ("Poop2")
    # --- Advanced Tab ---
    s.Button.ButtonMode     = ButtonSettings.ButtonModes(1)  # Jog
    s.Button.ButtonPosUnit1 = Decimal(10620.52)
    s.Button.ButtonPosUnit2 = Decimal(53102.59)

    s.Potentiometer.Positions[0]    = 20
    s.Potentiometer.VelocityUnit[0] = Decimal(1)
    s.Potentiometer.Positions[1]    = 50
    s.Potentiometer.VelocityUnit[1] = Decimal(1)
    s.Potentiometer.Positions[2]    = 80
    s.Potentiometer.VelocityUnit[2] = Decimal(1)
    s.Potentiometer.Positions[3]    = 100
    s.Potentiometer.VelocityUnit[3] = Decimal(1)

    print("  Y Axis settings applied to settings object.")


def main():
    # Uncomment if using simulated devices:
    SimulationManager.Instance.InitializeSimulations()

    print(f"\n{'='*59}")
    print(f"  Thorlabs Device Settings Restore")
    print(f"  Run at: {time.ctime(time.time())}")
    print(f"{'='*59}")

    try:
        print("\nBuilding device list...")
        DeviceManagerCLI.BuildDeviceList()

        serial_no_x = "83813444"
        serial_no_y = "83813440"

        device_x = TCubeDCServo.CreateTCubeDCServo(serial_no_x)
        device_y = TCubeDCServo.CreateTCubeDCServo(serial_no_y)

        print("Connecting to devices...")
        device_x.Connect(serial_no_x)
        device_y.Connect(serial_no_y)
        time.sleep(0.25)

        device_x.WaitForSettingsInitialized(5000)
        device_y.WaitForSettingsInitialized(5000)

        device_x.StartPolling(250)
        device_y.StartPolling(250)
        time.sleep(0.25)
        device_x.EnableDevice()
        device_y.EnableDevice()
        time.sleep(0.25)

        # --- X Axis ---
        motorConfig_x = device_x.LoadMotorConfiguration(serial_no_x)
        s_x = DCMotorSettings.GetSettings(motorConfig_x)
        restore_x_axis(s_x)
        device_x.SetSettings(s_x, True, True)  # True, True = persist to device memory
        time.sleep(0.25)
        print("  X Axis settings pushed to device.")

        # --- Y Axis ---
        motorConfig_y = device_y.LoadMotorConfiguration(serial_no_y)
        s_y = DCMotorSettings.GetSettings(motorConfig_y)
        restore_y_axis(s_y)
        device_y.SetSettings(s_y, True, True)
        time.sleep(0.25)
        print("  Y Axis settings pushed to device.")

        print(f"\n{'='*59}")
        print("  Restore complete.")
        print(f"{'='*59}\n")

    except Exception as e:
        print(f"\n[ERROR] {e}")

    finally:
        print("Disconnecting devices...")
        try:
            device_x.StopPolling()
            device_x.Disconnect()
        except Exception:
            pass
        try:
            device_y.StopPolling()
            device_y.Disconnect()
        except Exception:
            pass
        print("Done.")

    # Uncomment if using simulations:
    SimulationManager.Instance.UninitializeSimulations()


if __name__ == "__main__":
    main()