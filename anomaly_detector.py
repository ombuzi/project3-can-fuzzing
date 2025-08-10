#!/usr/bin/env python3
"""
CAN Bus Anomaly Detector  
Author: Frank Otieno  
Contact: frankotieno254@gmail.com

Detects and logs anomalous CAN frames by checking unusual length or IDs.
"""

import can
from datetime import datetime

def is_anomalous(msg):
    # Example anomaly criteria:
    if msg.dlc > 8:  # Invalid CAN data length
        return True
    if msg.arbitration_id < 0x100 or msg.arbitration_id > 0x7FF:
        return True
    # Add more checks as needed
    return False

def main():
    bus = can.interface.Bus(channel='vcan0', bustype='socketcan')
    log_file = open("anomaly_log.txt", "a")
    print("[+] Starting anomaly detection. Press Ctrl+C to stop.")

    try:
        while True:
            msg = bus.recv()
            if msg and is_anomalous(msg):
                alert = f"{datetime.now()} ANOMALY: ID={hex(msg.arbitration_id)} DLC={msg.dlc} Data={msg.data.hex()}\n"
                print(alert.strip())
                log_file.write(alert)
                log_file.flush()
    except KeyboardInterrupt:
        print("\n[+] Anomaly detection stopped by user.")
    finally:
        log_file.close()

if __name__ == "__main__":
    main()
