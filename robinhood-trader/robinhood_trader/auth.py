import os
import sys

import robin_stocks.robinhood as rs
from dotenv import load_dotenv


def login():
    load_dotenv()
    username = os.environ.get("ROBINHOOD_USERNAME")
    password = os.environ.get("ROBINHOOD_PASSWORD")
    if not username or not password:
        sys.exit(
            "Set ROBINHOOD_USERNAME and ROBINHOOD_PASSWORD (e.g. in a .env file) "
            "before running."
        )
    # robin_stocks prompts you interactively for an MFA/SMS code here if
    # Robinhood challenges the login.
    rs.login(username, password)


def logout():
    rs.logout()
