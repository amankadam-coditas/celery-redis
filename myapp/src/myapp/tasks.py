from src.myapp.celery_config import celery_app
import time

@celery_app.task
def add_numbers(x: int, y: int) -> int:
    time.sleep(20000)
    return x + y