# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
from enum import Enum


class PriceType(str, Enum):
    """Enum to distinguish possible trigger prices for stoplosses"""

    LAST = "last"
    MARK = "mark"
    INDEX = "index"
