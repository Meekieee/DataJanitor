"""Shared abstract base for dataset-processing operations."""
from abc import ABC, abstractmethod
from .loading import Dataset


class BaseProcessor(ABC):
    """Abstract parent for processors that consume a Dataset."""
    def __init__(self, dataset):
        if not isinstance(dataset, Dataset):
            raise TypeError("dataset must be a DataJanitor Dataset.")
        self._dataset = dataset

    def get_dataset(self):
        """Return the source Dataset."""
        return self._dataset

    @abstractmethod
    def process(self):
        """Run the processor's default operation."""
        raise NotImplementedError
