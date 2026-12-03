# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
import os


def running_in_docker() -> bool:
    """
    Check if we are running in a docker container
    """
    return os.environ.get("FT_APP_ENV") == "docker"
