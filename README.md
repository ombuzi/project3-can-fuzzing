# Project 3: CAN Bus ECU Firmware Fuzzing & Anomaly Detection

**Author:** Frank Otieno  
**Contact:** frankotieno254@gmail.com  

## Overview
This project fuzzes CAN bus traffic by sending malformed and random CAN frames to test ECU robustness.  
It also runs an anomaly detector to log unusual CAN messages based on length, ID, or data content.

## Setup
- Kali Linux with can-utils and python-can installed  
- Virtual CAN (`vcan0`) interface active

## Usage
- Run `fuzzer.py` to send fuzzed CAN frames  
- Run `anomaly_detector.py` to detect and log anomalies

