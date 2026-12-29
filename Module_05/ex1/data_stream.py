from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional, Union, cast


class DataStream(ABC):
    """Define a polymorphic batch stream interface."""

    def __init__(self, stream_id: str, stream_type: str) -> None:
        """Initialize an identifier, type, and processed counter."""
        self.stream_id = stream_id
        self.stream_type = stream_type
        self.processed_count = 0

    @abstractmethod
    def process_batch(self, data_batch: List[Any]) -> str:
        """Process a batch and return a stream-specific summary."""
        raise NotImplementedError

    def filter_data(
        self, data_batch: List[Any], criteria: Optional[str] = None
    ) -> List[Any]:
        """Filter batch items by a text criterion when one is supplied."""
        if criteria is None:
            return data_batch.copy()
        return [
            item for item in data_batch
            if criteria.lower() in str(item).lower()
        ]

    def get_stats(self) -> Dict[str, Union[str, int, float]]:
        """Return common stream statistics."""
        return {
            "stream_id": self.stream_id,
            "stream_type": self.stream_type,
            "processed_count": self.processed_count,
        }


class SensorStream(DataStream):
    """Process sensor reading dictionaries."""

    def __init__(self, stream_id: str) -> None:
        """Initialize the environmental sensor stream."""
        super().__init__(stream_id, "Environmental Data")
        self.average_temperature = 0.0

    def process_batch(self, data_batch: List[Any]) -> str:
        """Count sensor readings and report numeric temperature average."""
        try:
            self.processed_count += len(data_batch)
            temperatures: List[float] = []
            for item in data_batch:
                if not isinstance(item, dict):
                    continue
                reading = cast(Dict[str, Any], item)
                temperature = reading.get("temp")
                if isinstance(temperature, (int, float)):
                    temperatures.append(float(temperature))
            average = (
                sum(temperatures) / len(temperatures) if temperatures else 0
            )
            self.average_temperature = average
            return (
                f"Sensor analysis: {len(data_batch)} readings processed, "
                f"avg temp: {average}°C"
            )
        except Exception as error:
            return f"Sensor stream error: {error}"

    def get_stats(self) -> Dict[str, Union[str, int, float]]:
        """Return common counts and the latest average temperature."""
        stats = super().get_stats()
        stats["average_temperature"] = self.average_temperature
        return stats

    def filter_data(
        self, data_batch: List[Any], criteria: Optional[str] = None
    ) -> List[Any]:
        """Keep readings whose numeric temperature reaches the criterion."""
        if criteria is None:
            filtered: List[Any] = []
            for item in data_batch:
                if not isinstance(item, dict):
                    continue
                reading = cast(Dict[str, Any], item)
                if "temp" in reading:
                    filtered.append(item)
            return filtered
        try:
            threshold = float(criteria)
        except ValueError:
            return []
        filtered_with_criteria: List[Any] = []
        for item in data_batch:
            if not isinstance(item, dict):
                continue
            reading = cast(Dict[str, Any], item)
            temperature = reading.get("temp")
            if (
                isinstance(temperature, (int, float))
                and temperature >= threshold
            ):
                filtered_with_criteria.append(item)
        return filtered_with_criteria


class TransactionStream(DataStream):
    """Process transaction dictionaries."""

    def __init__(self, stream_id: str) -> None:
        """Initialize the financial transaction stream."""
        super().__init__(stream_id, "Financial Data")
        self.net_flow = 0.0

    def process_batch(self, data_batch: List[Any]) -> str:
        """Count transaction operations and report their net flow."""
        try:
            self.processed_count += len(data_batch)
            net_flow = 0.0
            for item in data_batch:
                if not isinstance(item, dict):
                    continue
                transaction = cast(Dict[str, Any], item)
                amount = transaction.get("amount")
                if isinstance(amount, (int, float)):
                    direction = transaction.get("direction")
                    net_flow += amount if direction == "buy" else -amount
            self.net_flow = net_flow
            return (
                f"Transaction analysis: {len(data_batch)} operations, "
                f"net flow: {net_flow:+g} units"
            )
        except Exception as error:
            return f"Transaction stream error: {error}"

    def get_stats(self) -> Dict[str, Union[str, int, float]]:
        """Return common counts and the latest net transaction flow."""
        stats = super().get_stats()
        stats["net_flow"] = self.net_flow
        return stats

    def filter_data(
        self, data_batch: List[Any], criteria: Optional[str] = None
    ) -> List[Any]:
        """Keep transactions above a numeric amount criterion."""
        if criteria is None:
            return [item for item in data_batch if isinstance(item, dict)]
        try:
            threshold = float(criteria)
        except ValueError:
            return []
        filtered: List[Any] = []
        for item in data_batch:
            if not isinstance(item, dict):
                continue
            transaction = cast(Dict[str, Any], item)
            amount = transaction.get("amount")
            if isinstance(amount, (int, float)) and amount >= threshold:
                filtered.append(item)
        return filtered


class EventStream(DataStream):
    """Process event records and count error events."""

    def __init__(self, stream_id: str) -> None:
        """Initialize the system event stream."""
        super().__init__(stream_id, "System Events")
        self.error_count = 0

    def process_batch(self, data_batch: List[Any]) -> str:
        """Count event records and report how many indicate errors."""
        try:
            self.processed_count += len(data_batch)
            error_count = sum(
                1 for item in data_batch
                if "error" in str(item).lower()
            )
            self.error_count = error_count
            return (
                f"Event analysis: {len(data_batch)} events, "
                f"{error_count} error detected"
            )
        except Exception as error:
            return f"Event stream error: {error}"

    def get_stats(self) -> Dict[str, Union[str, int, float]]:
        """Return common counts and the latest error count."""
        stats = super().get_stats()
        stats["errors"] = self.error_count
        return stats

    def filter_data(
        self, data_batch: List[Any], criteria: Optional[str] = None
    ) -> List[Any]:
        """Keep events containing the supplied text criterion."""
        if criteria is None:
            return data_batch.copy()
        return [
            item for item in data_batch
            if criteria.lower() in str(item).lower()
        ]


class StreamProcessor:
    """Process different DataStream implementations through one interface."""

    def __init__(self, streams: List[DataStream]) -> None:
        """Store the streams managed by this processor."""
        self.streams = streams

    def process(self, batches: List[List[Any]]) -> List[str]:
        """Send each batch to its matching stream and collect summaries."""
        results: List[str] = []
        for stream, batch in zip(self.streams, batches):
            try:
                results.append(stream.process_batch(batch))
            except Exception as error:
                results.append(f"Stream processing error: {error}")
        return results


def main() -> None:
    """Demonstrate three specialized streams and shared processing."""
    print("=== CODE NEXUS - POLYMORPHIC STREAM SYSTEM ===\n")
    sensor = SensorStream("SENSOR_001")
    transaction = TransactionStream("TRANS_001")
    events = EventStream("EVENT_001")
    streams: List[DataStream] = [sensor, transaction, events]
    batches: List[List[Any]] = [
        [{"temp": 22.5}, {"temp": 24.0, "humidity": 65}],
        [
            {"direction": "buy", "amount": 100},
            {"direction": "sell", "amount": 75},
        ],
        ["login", "error", "logout"],
    ]
    for stream, batch in zip(streams, batches):
        print(
            f"Initializing {stream.stream_type} Stream "
            f"{stream.stream_id}..."
        )
        print(stream.process_batch(batch))
    manager = StreamProcessor(streams)
    print("\n=== Polymorphic Stream Processing ===")
    for result in manager.process(batches):
        print(f"- {result}")
    print(f"Sensor stats: {sensor.get_stats()}")
    critical_sensors = sensor.filter_data(batches[0], "23")
    print(f"Filtered critical sensors: {len(critical_sensors)}")


if __name__ == "__main__":
    main()
