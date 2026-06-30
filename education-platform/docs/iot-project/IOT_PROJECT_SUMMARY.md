# IoT-Based Automatic Solar Panel Cleaning System (Group Project)

> This document summarizes a separate hardware/embedded-systems project for
> portfolio purposes. Unlike the Education Platform in this repository, it is
> a physical IoT system and is not reproduced here as runnable code, since
> its value comes from circuit design and embedded firmware running on
> physical microcontroller hardware (not something that can be "cloned and
> run" like a web app).

## Overview
A microcontroller-driven system that automatically detects dust accumulation
on solar panels and triggers a cleaning mechanism, reducing manual
maintenance and improving panel efficiency.

## My Contributions
- Co-designed the hardware circuit: sensor wiring (LDR/IR dust sensors),
  motor driver integration, and power distribution for the cleaning motor.
- Wrote embedded firmware (C/C++ on Arduino/ESP-class microcontroller) to:
  - Poll light/dust sensors at a fixed interval.
  - Compare readings against a calibrated threshold to detect dust buildup.
  - Drive a motor/wiper mechanism via a relay or H-bridge driver when the
    threshold is exceeded.
  - Publish sensor readings to an IoT dashboard / serial monitor for
    monitoring.
- Tested the system end-to-end on a physical solar panel rig, calibrating
  thresholds to reduce false triggers.

## System Architecture (high level)
```
[Dust/Light Sensor] -> [Microcontroller] -> [Decision Logic] -> [Motor Driver] -> [Wiper Motor]
                              |
                              v
                      [IoT Connectivity / Dashboard]
```

## Skills Demonstrated
- Embedded C/C++ programming on resource-constrained microcontrollers.
- Sensor calibration and noise handling.
- Circuit design: power regulation, motor driver selection, relay logic.
- IoT data publishing for remote monitoring.
- Team collaboration on a hardware + firmware co-design project.

## Resume Bullet
- Co-designed a microcontroller-driven IoT system to automate solar panel
  dust cleaning; contributed to hardware circuit design and embedded
  firmware, improving panel efficiency by reducing manual maintenance.

## Suggested Companion Repo (if you want this on GitHub too)
A typical structure for the firmware portion would be:
```
solar-panel-cleaner/
├── firmware/
│   └── solar_cleaner.ino      # Arduino/ESP firmware
├── hardware/
│   ├── circuit-diagram.png
│   └── bill-of-materials.md
├── docs/
│   └── calibration-notes.md
└── README.md
```
If you'd like, this can be generated as a full second repository with
firmware source code, a wiring diagram description, and a BOM — just ask.
