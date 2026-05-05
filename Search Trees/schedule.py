"""Tree-backed course schedule ADT."""

import csv
from typing import Iterable

from schedule_item import ScheduleItem
from search_trees import AVLTreeMap, BSTMap


class CourseSchedule:
    """Stores course schedule records using either a BST or AVL tree backend."""

    VALID_BACKENDS = {"bst", "avl"}

    def __init__(self, backend: str = "bst"):
        backend = backend.lower().strip()
        if backend not in self.VALID_BACKENDS:
            raise ValueError("backend must be 'bst' or 'avl'")

        self.backend_name = backend.upper()
        self._tree = BSTMap() if backend == "bst" else AVLTreeMap()
        self._size = 0

    def add_item(self, item: ScheduleItem) -> None:
        """Add or update one schedule item."""
        if self._tree.search(item.key) is None:
            self._size += 1
        self._tree.insert(item.key, item)

    def load_csv(self, filename: str) -> int:
        """Load schedule items from a read-only CSV file and return the number loaded."""
        loaded = 0
        with open(filename, "r", newline="", encoding="utf-8-sig") as csv_file:
            reader = csv.DictReader(csv_file)
            for row in reader:
                item = ScheduleItem.from_csv_row(row)
                self.add_item(item)
                loaded += 1
        return loaded

    def search(self, key: str) -> ScheduleItem | None:
        """Search for a course by its full tree key."""
        return self._tree.search(key.strip().upper())

    def all_items(self) -> Iterable[ScheduleItem]:
        """Yield all schedule items in sorted key order."""
        for _, item in self._tree.inorder_items():
            yield item

    def search_by_subject(self, subject: str) -> list[ScheduleItem]:
        """Return all courses matching the requested subject code."""
        return [item for item in self.all_items() if item.matches_subject(subject)]

    def height(self) -> int:
        """Return the tree height."""
        return self._tree.height()

    def size(self) -> int:
        """Return the number of unique records stored."""
        return self._size
