# Lab 2 — Object-Oriented Design

_Also available as a printable handout: `Lab-02-OOP-Handout.pdf`._
_Starter file: `smart_device.py` contains the class/exception skeleton with
TODOs. The bonus extension tasks are in `Extension.md`._

## Lab Scenario: The IoT Component

In massive distributed systems (like smart grids or industrial automation),
reliability is not achieved by one central script controlling everything, but
by designing robust, independent components that manage their own state. As we
move from basic scripting to systems engineering, we must create objects that
enforce rules and handle failures gracefully.

In this lab, you will design a `SmartDevice` class to simulate a
network-connected IoT node.

**Your goal:** build a component that encapsulates its identity (IP address,
ID) and lifecycle (connecting/disconnecting), while preventing invalid
operations.

---

## 1. File Setup

Create a new Python file named `smart_device.py`.

## 2. Define a Custom Exception

Before writing the main class, define a specific error type for our system.
This allows other parts of a system to catch specific network failures rather
than generic errors.

- **Task:** Create a class named `DeviceOfflineError` that inherits from
  Python's built-in `Exception` class.
- **Action:** It can simply contain `pass`, or call
  `super().__init__("Device is offline")`.

## 3. Class Structure & Constructor

Create a class named `SmartDevice`.

**Requirements:**

- **Attributes (type hinting required):**
  - `device_id`: a unique identifier. Must be typed as `int`.
  - `ip_address`: the simulated network address (e.g. `"192.168.1.10"`). Must
    be typed as `str`.
  - `is_online`: must be typed as `bool`. Default this to `False` in the
    constructor.
- **Constructor (`__init__`):**
  - Must accept `device_id` and `ip_address` as arguments.
  - **Docstring:** add a description of what the class represents.

## 4. State Management Methods

Implement methods to control the device's connection state.

- **`connect()`:**
  - **Signature:** `def connect(self) -> None:`
  - Sets `is_online` to `True`.
  - Prints: `Device [ID] connected to [IP]`
- **`disconnect()`:**
  - **Signature:** `def disconnect(self) -> None:`
  - Sets `is_online` to `False`.
  - Prints: `Device [ID] disconnected`

## 5. The Logic Method (with Error Handling)

Implement `send_status()`. This simulates the device trying to send data across
the network.

- **Signature:** the method must indicate that it returns a string:
  `def send_status(self) -> str:`
- **Logic:**
  1. Check if the device is online.
  2. **If online:** return a string (JSON-like format) containing the ID and
     status. Example: `"{id: 5, status: 'nominal'}"`.
  3. **If offline:** raise the `DeviceOfflineError` you created in Step 2. Do
     **not** just print an error; you must raise the exception.
- **Docstring:** clearly state that this method raises an error if the device
  is offline.

## 6. The String Representation

Implement the `__str__` magic method. This is essential for debugging logs.

- **Signature:** `def __str__(self) -> str:`
- **Task:** return a formatted string that summarizes the object.
- **Format example:** `"SmartDevice(ID: 5, IP: 192.168.1.10, Online: False)"`

## 7. Validation (The "Driver" Code)

Now that your class is defined, you must write code to prove it works. At the
bottom of your file, add a standard Python entry point:
`if __name__ == "__main__":`.

Inside this block, write code that performs the following steps:

1. **Instantiate:** create a `SmartDevice` object with a test IP and ID.
2. **Connect:** call the `connect()` method.
3. **Verify:** print the object (to test your `__str__` method).
4. **Send:** call `send_status()` and print the result.
5. **Trigger Error:** call `disconnect()`, then attempt to call `send_status()`
   again, and print the result.
6. **Catch Error:** wrap that final attempt in a `try`/`except` block to catch
   your `DeviceOfflineError` and print a confirmation message such as
   `"Success: Exception caught."`

---

## How to Submit Your Lab (2027 GitHub template workflow)

> The original 2026 handout linked to GitHub Classroom. Classroom was retired
> on August 28, 2026. Use the workflow below for 2027.

1. **Create your repository from the course template.** In Week 1 you will be
   given the course's GitHub organization/account. Create a **private**
   repository named `7855-202710-lab02-<yourgithubusername>` (or use the Lab 2
   starter if one is provided).
2. **Add collaborators:** add the instructor/TA GitHub account.
3. **Clone the repository** to your machine and open it in PyCharm or VS Code:

   ```bash
   git clone https://github.com/<you>/7855-202710-lab02-<yourgithubusername>.git
   cd 7855-202710-lab02-<yourgithubusername>
   ```

4. **Create your work:** add `smart_device.py` with your class, exception, and
   driver code as specified above.
5. **Test locally:** run the file (or `python smart_device.py`) and confirm your
   driver code and exception behave as expected.
6. **Commit and push:**

   ```bash
   git add smart_device.py
   git commit -m "Completed Lab 2 Smart Device implementation"
   git push origin main
   ```

7. **Submit in Learning Hub:** paste your repository URL and the commit SHA
   (the short hash shown in `git log --oneline -1`) into the Lab 2 dropbox. Make
   sure the instructor can see the repository.

_If your default branch is `master`, use `git push origin master`._
