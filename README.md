# FreeRTOS Real-Time Controller

[![tests](https://github.com/jyoshna-kwokutla-embedded/freertos-real-time-controller/actions/workflows/tests.yml/badge.svg)](https://github.com/jyoshna-kwokutla-embedded/freertos-real-time-controller/actions/workflows/tests.yml)

Real-time embedded controller firmware structure with three prioritized tasks: periodic sensor sampling, queue-based data transfer, and UART transmission. A low-priority health task provides an LED heartbeat for system liveness monitoring.

## Hardware and Tools

- Target MCU: STM32 (ARM Cortex-M)
- RTOS: FreeRTOS
- Peripherals: ADC, GPIO, UART, SPI, I2C, DMA
- Languages: Embedded C/C++ (firmware), Python (PC simulation and tests)
- Debug and measurement: JTAG, oscilloscope

## Architecture

```mermaid
flowchart LR
    S["Sensor task<br/>High priority, 100 ms"] -->|queue| C["Communication task<br/>Medium priority, UART"]
    H["Health task<br/>Low priority, 1 s LED heartbeat"]
```

Board photo and wiring diagram will be added with the STM32 hardware port.

## Demo

PC simulation output:

```text
[00] sensor_task: sampled 26 C, queued for transmission
[00] communication_task: transmitting 26 C over UART
[00] health_task: LED heartbeat, system alive
[01] sensor_task: sampled 28 C, queued for transmission
[01] communication_task: transmitting 28 C over UART
```

## Result

Sensor sampling every 100 ms with queue-based handoff to the communication task; 4 unit tests passing (queue delivery order, empty-queue handling, sensor range).

## Build and Run

```bash
python3 controller_simulation.py
python3 -m unittest test_controller_simulation -v
```

## Status

Started December 2026. Status: in development — PC simulation complete, STM32 FreeRTOS port next, followed by ADC/DMA integration and oscilloscope timing measurement.

## Hardware Design

Custom 2-layer PCB designed in Altium Designer: STM32F411CEU6, BME280 I2C sensor, USB-C 5 V input with AMS1117-3.3 regulator, 8 MHz crystal, UART and SWD headers, reset/boot buttons, heartbeat LED.

Schematic, PCB layout, 3D board render (render, not a photograph), and bill of materials are in the `Hardware/` folder.

Status: board designed and routed; fabrication and bring-up pending.
