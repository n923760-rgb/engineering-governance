import unittest
from unittest import mock

from test_vps_capacity_observer import observer


class CapacityObserverR2Tests(unittest.TestCase):

    def memory(self, content):
        with mock.patch.object(
            observer.Path, "read_text", return_value=content
        ):
            return observer.read_memory()

    def test_zero_memory_is_valid(self):
        data = self.memory(
            "MemTotal: 8192000 kB\n"
            "MemAvailable: 0 kB\n"
            "SwapTotal: 0 kB\n"
            "SwapFree: 0 kB\n"
        )
        self.assertEqual(data["available_mib"], 0)
        self.assertEqual(data["status"], "OBSERVED")

    def test_missing_swap_is_partial(self):
        data = self.memory(
            "MemTotal: 8192000 kB\n"
            "MemAvailable: 4096000 kB\n"
        )
        self.assertIsNone(data["swap_total_mib"])
        self.assertIsNone(data["swap_free_mib"])
        self.assertEqual(data["status"], "PARTIAL")

    def test_invalid_memory_counters(self):
        data = self.memory(
            "MemTotal: 1024 kB\n"
            "MemAvailable: 2048 kB\n"
        )
        self.assertEqual(data["status"], "UNKNOWN")

    def test_invalid_swap_counters(self):
        data = self.memory(
            "MemTotal: 8192000 kB\n"
            "MemAvailable: 4096000 kB\n"
            "SwapTotal: 1024 kB\n"
            "SwapFree: 2048 kB\n"
        )
        self.assertEqual(data["status"], "UNKNOWN")

    def test_container_state_counts(self):
        data = observer.docker_status_counts(
            "running|healthy\n"
            "running|\n"
            "exited|\n"
            "created|\n"
            "paused|healthy\n"
            "restarting|\n"
        )
        self.assertEqual(data["total_containers"], 6)
        self.assertEqual(data["running_containers"], 2)
        self.assertEqual(data["nonrunning_containers"], 4)
        self.assertEqual(data["healthy"], 1)
        self.assertEqual(data["health_unreported"], 1)

    def test_unexpected_docker_output(self):
        for text in (
            "invalid",
            "unexpected|healthy",
            "running|unexpected",
        ):
            with self.subTest(text=text):
                self.assertEqual(
                    observer.docker_status_counts(text)["status"],
                    "UNKNOWN",
                )

    def test_empty_docker_inventory(self):
        data = observer.docker_status_counts("")
        self.assertEqual(data["total_containers"], 0)
        self.assertEqual(data["status"], "OBSERVED")


class DockerCompatibilityTests(unittest.TestCase):

    def test_explicit_no_healthcheck(self):
        data = observer.docker_status_counts(
            chr(10).join((
                "running|none",
                "running|",
                "running|healthy",
                "exited|none",
            ))
        )
        self.assertEqual(data["status"], "OBSERVED")
        self.assertEqual(data["total_containers"], 4)
        self.assertEqual(data["running_containers"], 3)
        self.assertEqual(data["exited_containers"], 1)
        self.assertEqual(data["health_unreported"], 2)
        self.assertEqual(data["healthy"], 1)

    def test_no_healthcheck_not_healthy(self):
        data = observer.docker_status_counts(
            "running|none"
        )
        self.assertEqual(data["healthy"], 0)
        self.assertEqual(data["health_unreported"], 1)

    def test_unknown_health_remains_unknown(self):
        data = observer.docker_status_counts(
            "running|unexpected"
        )
        self.assertEqual(data["status"], "UNKNOWN")
