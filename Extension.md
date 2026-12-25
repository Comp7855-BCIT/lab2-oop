# Lab 2 — Object-Oriented Design (Extension)

**Goal:** Refactor your code to enforce rules (interfaces) and handle
specialized devices (inheritance/polymorphism).

## Scenario Update

Your prototype was successful, but the engineering manager now wants to scale
the system. We need to support various device types (thermostats, security
cameras) without rewriting the core system code. You have been assigned three
architectural tasks.

## Task A: Enforce a Contract (The Interface)

The system requires a strict rule: **all** future devices must be able to
connect and disconnect.

1. **Requirement:** define an **abstract base class** named `IoTInterface`.
2. **Contract:** it must enforce that any subclass implements two methods:
   `connect` and `disconnect`.
3. **Refactor:** update your existing `SmartDevice` class to implement this
   interface.

## Task B: Create a Specialized Device

We need a device that manages environmental control.

1. **Requirement:** create a class named `SmartThermostat` that inherits from
   `SmartDevice`.
2. **State:** in addition to ID and IP, it must store a `temperature`
   (`integer`).
3. **Behavior:**
   - **Initialization:** it must correctly initialize the parent class's
     attributes (ID, IP) while setting its own temperature.
   - **New feature:** add an `adjust_temp(new_temp)` method that updates the
     temperature and logs the change.
   - **Overriding:** override `send_status()` to return a JSON string that
     includes the current temperature (unlike the generic device).

## Task C: Implement Polymorphism

The maintenance team needs a tool to reboot devices remotely, regardless of
what kind of device it is.

1. **Requirement:** create a standalone function (outside any class) named
   `cycle_device_power`.
2. **Input:** it must accept a single argument: **any object** that adheres to
   `IoTInterface`.
3. **Logic:** the function should connect the device and then immediately
   disconnect it.
4. **Constraint:** the function must work unchanged for both a `SmartDevice`
   and a `SmartThermostat`.

## Validation (The Driver Code)

Update your `if __name__ == "__main__":` block to prove your architecture works:

1. Instantiate a `SmartDevice` and a `SmartThermostat`.
2. Pass **both** objects into `cycle_device_power` to demonstrate that the
   function handles them equally (polymorphism).
3. Verify that `SmartThermostat` correctly reports its temperature when
   `send_status()` is called.

## Submission (2027)

1. Run your file in PyCharm or the terminal and confirm the output matches the
   expected behavior.
2. Commit and push `smart_device.py` to your private Lab 2 repository and paste
   the repository URL plus commit SHA in the Learning Hub dropbox.
