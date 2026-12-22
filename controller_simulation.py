"""FreeRTOS real-time controller simulation.

Models the task structure of the embedded controller on a PC before
porting to STM32 hardware:

- Sensor task (high priority, 100 ms period): samples sensor data.
- Communication task (medium priority): sends readings from a queue.
- Health task (low priority, 1 s period): LED heartbeat.

Run: python3 controller_simulation.py
"""

import queue
import random
import time

sensor_queue: queue.Queue[int] = queue.Queue()


def sensor_task(tick: int) -> None:
    """Sample the sensor (ADC on hardware) and enqueue the reading."""
    value = random.randint(20, 30)  # simulated temperature in degrees C
    sensor_queue.put(value)
    print(f"[{tick:02d}] sensor_task: sampled {value} C, queued for transmission")


def communication_task(tick: int) -> None:
    """Dequeue the latest reading and transmit it (UART on hardware)."""
    if not sensor_queue.empty():
        value = sensor_queue.get()
        print(f"[{tick:02d}] communication_task: transmitting {value} C over UART")


def health_task(tick: int) -> None:
    """Toggle the status LED to indicate system liveness."""
    print(f"[{tick:02d}] health_task: LED heartbeat, system alive")


def main() -> None:
    for tick in range(10):
        sensor_task(tick)          # 100 ms period on hardware
        communication_task(tick)   # runs when data is ready
        if tick % 5 == 0:
            health_task(tick)      # 1 s period on hardware
        time.sleep(0.2)

    print("Simulation complete.")


if __name__ == "__main__":
    main()
