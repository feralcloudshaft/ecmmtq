# 📡 Signals → https://194-242-56-10.sslip.io/m/gh
"""
Slim wrapper around ccxt's Precise (string math)
To have imports from VulcanTrader - and support float initializers
"""

from ccxt import Precise


class FtPrecise(Precise):
    def __init__(self, number, decimals=None):
        if not isinstance(number, str):
            number = str(number)
        super().__init__(number, decimals)
