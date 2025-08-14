from abc import ABC, abstractmethod


class SafeStrategy(ABC):

    @abstractmethod
    def is_safe(self, report: list) -> bool:
        pass


class DecreaseStrategy(SafeStrategy):

    def is_safe(self, report: list) -> bool:
        for i in range(1, len(report)):
            if not (report[i] < report[i - 1]
                    and 1 <= abs(report[i] - report[i - 1]) <= 3):
                return False
        return True


class IncreaseStrategy(SafeStrategy):

    def is_safe(self, report: list) -> bool:
        for i in range(1, len(report)):
            if not (report[i] > report[i - 1]
                    and 1 <= abs(report[i] - report[i - 1]) <= 3):
                return False
        return True


class DampenerStrategy(SafeStrategy):
    """Wraps a base strategy and allows removing at most one level."""

    def __init__(self, strategy: SafeStrategy):
        self.__strategy = strategy

    def is_safe(self, report: list) -> bool:
        # Already safe without removing anything
        if self.__strategy.is_safe(report):
            return True
        # Try removing one element
        for i in range(len(report)):
            if self.__strategy.is_safe(report[:i] +
                                       report[i + 1:]):  # <-- fixed slice
                return True
        return False


class ReportChecker:

    def __init__(self, strategy: SafeStrategy):
        self.__strategy = strategy

    @property
    def strategy(self):
        return self.__strategy

    @strategy.setter
    def strategy(self, value):
        self.__strategy = value

    def is_safe(self, report):
        return self.__strategy.is_safe(report)


if __name__ == "__main__":
    safe_reports = 0
    safe_reports_with_dampener = 0

    report_checker = ReportChecker(IncreaseStrategy())
    def is_increase(arr: list):
        # checks if the list should be increasing
        # by checking the first and last numbers to validate a generic pattern
        return arr[0] < arr[-1]
    with open("test.txt") as f:
        for line in f:
            if not line.strip():
                continue
            report = [int(s) for s in line.split()]

            strategy = IncreaseStrategy() if is_increase(report) else DecreaseStrategy()
            
            report_checker.strategy = strategy
            safe_reports += report_checker.is_safe(report)
            
            report_checker.strategy = DampenerStrategy(strategy)
            safe_reports_with_dampener += report_checker.is_safe(report)



    print("Safe reports (original rules):", safe_reports)
    print("Safe reports (with Problem Dampener):", safe_reports_with_dampener)
