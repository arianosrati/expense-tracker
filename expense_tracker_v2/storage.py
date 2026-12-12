import json
from pathlib import Path
from tempfile import NamedTemporaryFile
from typing import Iterable

from exceptions import StorageError, ValidationError
from models import Expense


class JsonStorage:
    def __init__(self, file_path: str | Path):
        self.file_path = Path(file_path)

    def load(self) -> list[Expense]:
        try:
            with self.file_path.open("r", encoding="utf-8") as file:
                raw = json.load(file)
            if not isinstance(raw, list):
                raise ValidationError("JSON root must be a list.")
            expenses = [Expense.from_dict(item) for item in raw]
            ids = [expense.id for expense in expenses]
            if len(ids) != len(set(ids)):
                raise ValidationError("Duplicate expense IDs in storage.")
            return expenses
        except FileNotFoundError:
            return []
        except (OSError, UnicodeError, ValueError, ValidationError) as exc:
            raise StorageError(
                f"Cannot load {self.file_path}. Original data was not changed."
            ) from exc

    def save(self, expenses: Iterable[Expense]) -> None:
        """Write to a temporary file before replacing the previous JSON."""
        temp_path = None
        try:
            self.file_path.parent.mkdir(parents=True, exist_ok=True)
            with NamedTemporaryFile(mode="w", encoding="utf-8", delete=False,
                                    dir=self.file_path.parent) as file:
                temp_path = Path(file.name)
                json.dump([expense.to_dict() for expense in expenses], file,
                          ensure_ascii=False, indent=4)
                file.write("\n")
            temp_path.replace(self.file_path)
        except (OSError, UnicodeError, ValueError, TypeError) as exc:
            raise StorageError(f"Cannot save {self.file_path}.") from exc
        finally:
            if temp_path is not None:
                try:
                    temp_path.unlink(missing_ok=True)
                except OSError:
                    pass  # Cleanup failure must not mask the original error.
