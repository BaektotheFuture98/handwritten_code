from fastapi import FastAPI

from app.core.config import config
from app.core.logging import setup_logging

setup_logging()

def main():
    print("Hello from fastapi!")

if __name__ == "__main__":
    main()
