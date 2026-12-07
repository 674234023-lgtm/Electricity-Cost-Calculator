# pages/__init__.py
from .bubble_page import BubbleSortVisualizer
from .insertion_page import InsertionSort
from .merge_page import MergeSortVisualizer
from .sequential_page import SequentialSearchVisualizer
from .binary_page import BinarySearchVisualizer
from .selection_page import SelectionSortVisualizer

__all__ = [
    "BubbleSortVisualizer",
    "InsertionSort",
    "MergeSortVisualizer",
    "SequentialSearchVisualizer",
    "BinarySearchVisualizer",
    "SelectionSortVisualizer",
]
