import argparse
import os

from amiga_package import ops

from app.IApp import IApp
from dependencyinjection.di_container import DIContainer

# Must come before kivy imports
os.environ["KIVY_NO_ARGS"] = "1"

if __name__ == "__main__":
    parser = argparse.ArgumentParser(prog="template-app")

    # Add additional command line arguments here

    args = parser.parse_args()

    # Start our app.
    container = DIContainer.build_container()
    container[IApp].run()