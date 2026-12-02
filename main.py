"""Entry point of SMRIS AI Surveillance: `python main.py`."""

import os
from UI.app import App


if __name__ == '__main__':
    # Assets, models and recordings use paths relative to the repository root
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    app = App()
    app.run()
