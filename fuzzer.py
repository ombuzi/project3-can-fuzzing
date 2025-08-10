#!/usr/bin/env python3
"""
CAN Bus Fuzzer  
Author: Frank Otieno  
Contact: frankotieno254@gmail.com

Sends randomized CAN frames to test ECU robustness.
"""

import can
import random
import time

def random_can_frame():
    arbitration_id = random.randint(0x100, 0x7FF)  # Standard 11-bit ID range
    data_length = random.randint(0, 8)
    data = [random.randint(0, 255) for _ in range(data_length)]
    return can.Message(arbitration_id=arbitration_id, data=data, is_extended_id=False)

def main():
    bus = can.interface.Bus(channel='vcan0', bustype='socketcan')
    print("[+] Starting CAN bus fuzzing. Press Ctrl+C to stop.")
    try:
        while True:
            msg = random_can_frame()
            bus.send(msg)
            print(f"Sent fuzzed frame: ID={hex(msg.arbitration_id)} Data={msg.data.hex()}")
            time.sleep(0.05)  # 20 messages per second
    except KeyboardInterrupt:
        print("\n[+] Fuzzing stopped by user.")

if __name__ == "__main__":
    main()
