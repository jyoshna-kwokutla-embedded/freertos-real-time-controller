"""Unit tests for the FreeRTOS controller simulation.

Run: python3 -m unittest test_controller_simulation -v
"""

import unittest

import controller_simulation as controller


class ControllerSimulationTests(unittest.TestCase):
    def setUp(self) -> None:
        while not controller.sensor_queue.empty():
            controller.sensor_queue.get()

    def test_sensor_task_enqueues_one_reading_in_range(self) -> None:
        controller.sensor_task(0)
        self.assertEqual(controller.sensor_queue.qsize(), 1)
        value = controller.sensor_queue.get()
        self.assertGreaterEqual(value, 20)
        self.assertLessEqual(value, 30)

    def test_communication_task_drains_queue(self) -> None:
        controller.sensor_task(0)
        controller.communication_task(0)
        self.assertTrue(controller.sensor_queue.empty())

    def test_communication_task_handles_empty_queue(self) -> None:
        controller.communication_task(0)  # must not raise
        self.assertTrue(controller.sensor_queue.empty())

    def test_readings_are_delivered_in_order(self) -> None:
        for value in (21, 25, 29):
            controller.sensor_queue.put(value)
        delivered = [controller.sensor_queue.get() for _ in range(3)]
        self.assertEqual(delivered, [21, 25, 29])


if __name__ == "__main__":
    unittest.main()
