from abc import ABC, abstractmethod


class BaseReport(ABC):
    """Абстрактный базовый класс для всех отчетов"""

    @abstractmethod
    def generate(self, data: list[dict]):
        pass
