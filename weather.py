"""weather.py

Classes for weather readings and the storm predictor.
Authors: Jennifer Salto, Reza Jangi, Bilal Anwar
Course: AAI/CPE/EE 551
Date: December 2026
"""


class WeatherReading:
    """One sol of Martian weather."""

    def __init__(self, sol, optical_depth, pressure, temperature):
        self.sol = sol
        self.optical_depth = optical_depth
        self.pressure = pressure
        self.temperature = temperature

    def __str__(self):
        return f"Sol {self.sol} | Optical depth {self.optical_depth:.2f}"

    def __lt__(self, other):
        """Order readings by optical depth so they can be sorted."""
        return self.optical_depth < other.optical_depth


class DustReading(WeatherReading):
    """A weather reading with a storm status."""

    def __init__(self, sol, optical_depth, pressure, temperature, status="Steady"):
        super().__init__(sol, optical_depth, pressure, temperature)
        self.status = status

    def __str__(self):
        return f"{super().__str__()} | {self.status}"


class StormPredictor:
    """Holds a list of readings (composition) and summarizes them."""

    def __init__(self, readings, threshold=1.0):
        if len(readings) < 2:
            raise ValueError("At least two readings are needed to find a trend.")
        self.readings = list(readings)
        self.threshold = threshold

    def classify(self, tolerance=0.02):
        """Label each reading by its change since the previous one."""
        previous = self.readings[0]
        for reading in self.readings:
            change = reading.optical_depth - previous.optical_depth
            if change > tolerance:
                reading.status = "Rising"
            elif change < -tolerance:
                reading.status = "Falling"
            else:
                reading.status = "Steady"
            previous = reading

    def sols_above_threshold(self):
        """Return the sols whose optical depth is at or above the threshold."""
        return [r.sol for r in self.readings if r.optical_depth >= self.threshold]
