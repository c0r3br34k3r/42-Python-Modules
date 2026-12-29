from abc import ABC, abstractmethod
from typing import Any, List, cast


class DataProcessor(ABC):
    """Define the shared interface for data processors."""

    @abstractmethod
    def process(self, data: Any) -> str:
        """Process data and return a result description."""
        raise NotImplementedError

    @abstractmethod
    def validate(self, data: Any) -> bool:
        """Return whether data suits this processor."""
        raise NotImplementedError

    def format_output(self, result: str) -> str:
        """Add the common output label to a result."""
        return f"Output: {result}"


class NumericProcessor(DataProcessor):
    """Process lists of numeric values."""

    def validate(self, data: Any) -> bool:
        """Return whether every list item is a number."""
        if not isinstance(data, list):
            return False
        values = cast(List[Any], data)  # type: ignore[redundant-cast]
        for value in values:
            if not isinstance(value, (int, float)):
                return False
        return True

    def process(self, data: Any) -> str:
        """Return count, sum, and average for numeric input."""
        try:
            if not self.validate(data):
                return "Invalid data type"
            numeric_data = data
            count = len(numeric_data)
            total = sum(numeric_data)
            average = total / count if count else 0
            return (
                f"Processed {count} numeric values, "
                f"sum={total}, avg={average}"
            )
        except Exception as error:
            return f"Error processing data: {error}"


class TextProcessor(DataProcessor):
    """Process text and report its size."""

    def validate(self, data: Any) -> bool:
        """Return whether input is text."""
        return isinstance(data, str)

    def process(self, data: Any) -> str:
        """Return character and word counts for text input."""
        try:
            if not isinstance(data, str) or not self.validate(data):
                return "Invalid data type"
            return (
                f"Processed text: {len(data)} characters, "
                f"{len(data.split())} words"
            )
        except Exception as error:
            return f"Error processing data: {error}"


class LogProcessor(DataProcessor):
    """Process log messages and identify their level."""

    def validate(self, data: Any) -> bool:
        """Return whether input is text."""
        return isinstance(data, str)

    def process(self, data: Any) -> str:
        """Return a log-level description for text input."""
        try:
            if not isinstance(data, str) or not self.validate(data):
                return "Invalid log data"
            if "ERROR" in data:
                level = "ERROR"
            elif "WARNING" in data:
                level = "WARNING"
            elif "INFO" in data:
                level = "INFO"
            else:
                level = "UNKNOWN"
            parts = data.split(":", 1)
            message = parts[1].strip() if len(parts) > 1 else data
            label = "ALERT" if level in ("ERROR", "WARNING") else level
            return f"[{label}] {level} level detected: {message}"
        except Exception as error:
            return f"Error processing data: {error}"


def main() -> None:
    """Demonstrate specialized and polymorphic processing."""
    print("=== CODE NEXUS - DATA PROCESSOR FOUNDATION ===\n")
    processors: list[tuple[DataProcessor, Any]] = [
        (NumericProcessor(), [1, 2, 3, 4, 5]),
        (TextProcessor(), "Hello Nexus World"),
        (LogProcessor(), "ERROR: Connection timeout"),
    ]
    for processor, data in processors:
        print(f"Processing data: {data}")
        if processor.validate(data):
            print(f"Validation: {processor.__class__.__name__} verified")
        print(processor.format_output(processor.process(data)))
    print("\n=== Polymorphic Processing Demo ===")
    for index, (processor, data) in enumerate(processors, start=1):
        print(f"Result {index}: {processor.process(data)}")
    print("\nFoundation systems online. Nexus ready for advanced streams.")


if __name__ == "__main__":
    main()
