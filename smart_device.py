"""Lab 2 starter — SmartDevice (Object-Oriented Design).

Complete the TODOs following README.md (and optionally Extension.md).
"""

from __future__ import annotations


class DeviceOfflineError(Exception):
    """Raised when a SmartDevice operation requires the device to be online."""

    pass


class SmartDevice:
    """A network-connected IoT device with an identity and connection state."""

    def __init__(self, device_id: int, ip_address: str) -> None:
        self.device_id: int = device_id
        self.ip_address: str = ip_address
        self.is_online: bool = False

    def connect(self) -> None:
        """Mark the device online and print a confirmation."""
        # TODO: set is_online to True and print
        # "Device [ID] connected to [IP]"
        raise NotImplementedError

    def disconnect(self) -> None:
        """Mark the device offline and print a confirmation."""
        # TODO: set is_online to False and print
        # "Device [ID] disconnected"
        raise NotImplementedError

    def send_status(self) -> str:
        """Return a JSON-like status string, or raise DeviceOfflineError."""
        # TODO: if online, return a string like "{id: 5, status: 'nominal'}"
        # if offline, raise DeviceOfflineError
        raise NotImplementedError

    def __str__(self) -> str:
        """Return a readable summary of the device."""
        # TODO: e.g. "SmartDevice(ID: 5, IP: 192.168.1.10, Online: False)"
        raise NotImplementedError


if __name__ == "__main__":
    # TODO (Driver code):
    # 1. Instantiate a SmartDevice
    # 2. connect()
    # 3. print(device)
    # 4. print(device.send_status())
    # 5. disconnect(), then try send_status() inside try/except
    #    and print "Success: Exception caught."
    pass
