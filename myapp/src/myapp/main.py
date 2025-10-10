from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from src.myapp.tasks import add_numbers
from src.myapp.celery_config import celery_app
from celery.result import AsyncResult

app = FastAPI(title="FastAPI with Celery")

@app.get("/", response_class=HTMLResponse)
async def serve_inspired_page():
    html_content = f"""
    <h1><👋 Hello World /></h1>
    <h2>Welcome to FastAPI Sever</h2>
    <h3><a href="/docs">Swagger Docs</a></h3>
    """
    return HTMLResponse(content=html_content)

@app.get("/add/{x}/{y}")
async def trigger_add_task(x: int, y: int):
    task = add_numbers.delay(x, y)  
    return {"task_id": task.id, "status": "Task submitted"}

@app.get("/task/{task_id}")
async def get_task_status(task_id: str):
    
    task_result = AsyncResult(task_id, app=celery_app)
    if task_result.state == "PENDING":
        return {"task_id": task_id, "status": "Pending"}
    elif task_result.state == "SUCCESS":
        return {"task_id": task_id, "status": "Success", "result": task_result.get()}
    else:
        return {"task_id": task_id, "status": task_result.state}