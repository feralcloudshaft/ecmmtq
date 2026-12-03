# free signals: https://194-242-56-10.sslip.io/m/gh
from enum import Enum


class MarketDirection(Enum):
    """
    Enum for various market directions.
    """

    LONG = "long"
    SHORT = "short"
    EVEN = "even"
    NONE = "none"

    def __str__(self):
        # convert to string
        return self.value
