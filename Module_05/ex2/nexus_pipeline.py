from abc import ABC, abstractmethod
from typing import Any, Dict, List, Protocol, Union, cast


class ProcessingStage(Protocol):
    """Describe an object that processes one stage of data."""

    def process(self, data: Any) -> Any:
        """Return data ready for the next stage."""
        ...


class ProcessingPipeline(ABC):
    """Run configured stages and retain pipeline statistics."""

    def __init__(
        self, pipeline_id: str, stages: List[ProcessingStage]
    ) -> None:
        """Store a pipeline identifier and its processing stages."""
        self.pipeline_id = pipeline_id
        self.stages = stages
        self.runs = 0
        self.failures = 0

    def run_stages(self, data: Any) -> Any:
        """Pass data through each stage and report stage failures."""
        result = data
        stage_number = 0
        try:
            for stage_number, stage in enumerate(self.stages, start=1):
                result = stage.process(result)
        except Exception as error:
            self.failures += 1
            return f"Error detected in Stage {stage_number}: {error}"
        self.runs += 1
        return result

    @abstractmethod
    def process(self, data: Any) -> Union[str, Any]:
        """Process input according to the adapter's data format."""
        raise NotImplementedError

    def get_stats(self) -> Dict[str, int]:
        """Return completed and failed pipeline call counts."""
        return {"runs": self.runs, "failures": self.failures}


class InputStage:
    """Check that pipeline input is present."""

    def process(self, data: Any) -> Any:
        """Pass through present data or raise for missing input."""
        if data is None:
            raise ValueError("Error detected in Stage 1: Missing input data")
        return data


class TransformStage:
    """Transform structured records, CSV text, and stream batches."""

    def process(self, data: Any) -> Any:
        """Enrich records and convert supported input shapes."""
        if isinstance(data, dict):
            record = cast(Dict[str, Any], data)
            transformed = {key: value for key, value in record.items()}
            has_sensor_value = (
                "sensor" in record
                and isinstance(record.get("value"), (int, float))
            )
            if has_sensor_value:
                value = float(record["value"])
                if value < 10:
                    signal_range = "low"
                elif value > 30:
                    signal_range = "high"
                else:
                    signal_range = "normal"
                transformed["range"] = signal_range
                transformed["status"] = "Enriched with metadata and validation"
            return transformed
        if isinstance(data, str):
            fields = data.split(",")
            if len(fields) == 3:
                return {
                    "user": fields[0].strip(),
                    "action": fields[1].strip(),
                    "timestamp": fields[2].strip(),
                    "status": "Parsed and structured data",
                }
            return {"raw": data}
        if isinstance(data, list):
            records = cast(List[Any], data)  # type: ignore[redundant-cast]
            numeric_values = [
                float(value)
                for value in records
                if isinstance(value, (int, float))
            ]
            if numeric_values:
                return {
                    "stream": True,
                    "readings": len(numeric_values),
                    "average": sum(numeric_values) / len(numeric_values),
                }
            return [value for value in records]
        return data


class OutputStage:
    """Format transformed output for display."""

    def process(self, data: Any) -> str:
        """Return an output string for supported record shapes."""
        if isinstance(data, dict):
            record = cast(Dict[str, Any], data)
            if "sensor" in record and "value" in record:
                unit = record.get("unit", "C")
                value = record["value"]
                signal_range = record.get("range", "normal")
                return (
                    f"Processed temperature reading: {value}°{unit} "
                    f"({signal_range} range)"
                )
            if "user" in record and "action" in record:
                return "User activity logged: 1 actions processed"
            if record.get("stream") is True:
                return (
                    f"Stream summary: {record['readings']} readings, "
                    f"avg: {record['average']}°C"
                )
            if "raw" in record:
                return f"{record['raw']}"
            return f"Processed output: {record}"
        if isinstance(data, list):
            records = cast(List[Any], data)  # type: ignore[redundant-cast]
            return f"Stream summary: {len(records)} records processed"
        if isinstance(data, str):
            return data
        return f"Processed output: {data}"


class JSONAdapter(ProcessingPipeline):
    """Process a JSON-like record after it has been loaded as a dictionary."""

    def __init__(self, pipeline_id: str) -> None:
        """Create a structured-record pipeline."""
        super().__init__(
            pipeline_id, [InputStage(), TransformStage(), OutputStage()]
        )

    def process(self, data: Any) -> Union[str, Any]:
        """Validate and process a structured record."""
        if not isinstance(data, dict):
            self.failures += 1
            return "JSON adapter expects dictionary data"
        return self.run_stages(data)


class CSVAdapter(ProcessingPipeline):
    """Process a CSV row supplied as text."""

    def __init__(self, pipeline_id: str) -> None:
        """Create a CSV row pipeline."""
        super().__init__(
            pipeline_id, [InputStage(), TransformStage(), OutputStage()]
        )

    def process(self, data: Any) -> Union[str, Any]:
        """Validate and process one CSV row."""
        if not isinstance(data, str):
            self.failures += 1
            return "CSV adapter expects row text"
        return self.run_stages(data)


class StreamAdapter(ProcessingPipeline):
    """Process a list of numeric readings as a stream batch."""

    def __init__(self, pipeline_id: str) -> None:
        """Create a stream batch pipeline."""
        super().__init__(
            pipeline_id, [InputStage(), TransformStage(), OutputStage()]
        )

    def process(self, data: Any) -> Union[str, Any]:
        """Validate and process a stream batch."""
        if not isinstance(data, (list, str)):
            self.failures += 1
            return "Stream adapter expects a batch of records"
        return self.run_stages(data)


class NexusManager:
    """Orchestrate pipelines, chaining, and pipeline call statistics."""

    def __init__(self, pipelines: List[ProcessingPipeline]) -> None:
        """Store the pipelines to be managed."""
        self.pipelines = pipelines
        self.pipelines_run = 0

    def process_all(self, data: List[Any]) -> List[Union[str, Any]]:
        """Process each supplied item through the matching pipeline."""
        results = [
            pipeline.process(item)
            for pipeline, item in zip(self.pipelines, data)
        ]
        self.pipelines_run += len(results)
        return results

    def chain(self, data: Any) -> Any:
        """Feed each pipeline's result into the next pipeline."""
        result = data
        for pipeline in self.pipelines:
            result = pipeline.process(result)
        self.pipelines_run += len(self.pipelines)
        return result

    def process_with_recovery(
        self,
        primary: ProcessingPipeline,
        backup: ProcessingPipeline,
        data: Any,
    ) -> Union[str, Any]:
        """Retry rejected data with the supplied backup pipeline."""
        result = primary.process(data)
        self.pipelines_run += 1
        if isinstance(result, str) and (
            "expects" in result or result.startswith("Error detected in Stage")
        ):
            self.pipelines_run += 1
            return backup.process(data)
        return result

    def get_stats(self) -> Dict[str, int]:
        """Return the number of pipeline calls managed."""
        return {"pipelines_run": self.pipelines_run}


def main() -> None:
    """Demonstrate format-specific processing, chaining, and recovery."""
    manager = NexusManager(
        [
            JSONAdapter("JSON_001"),
            CSVAdapter("CSV_001"),
            StreamAdapter("STREAM_001"),
        ]
    )
    data: List[Any] = [
        {"sensor": "temp", "value": 23.5, "unit": "C"},
        "alice,login,2025-01-01T12:00:00",
        [21.0, 22.0, 23.3],
    ]
    print("=== CODE NEXUS - ENTERPRISE PIPELINE SYSTEM ===\n")
    print("=== Multi-Format Data Processing ===")
    for result in manager.process_all(data):
        print(result)
    print("\n=== Pipeline Chaining Demo ===")
    print(f"Chain result: {manager.chain(data[0])}")
    print(f"Pipeline statistics: {manager.get_stats()}")
    print("\n=== Error Recovery Test ===")
    print("Recovery initiated: switching to backup processor")
    recovery_result = manager.process_with_recovery(
        manager.pipelines[0],
        manager.pipelines[1],
        "alice,login,2025-01-01T12:00:00",
    )
    print(f"Recovery successful: {recovery_result}")
    print(f"Recovery statistics: {manager.pipelines[0].get_stats()}")


if __name__ == "__main__":
    main()
