from fastapi import FastAPI, HTTPException
from prometheus_fastapi_instrumentator import Instrumentator
import redis
import time
import random

app = FastAPI()

# Database: Redis 
redis_client = redis.Redis(host='redis', port=6379, db=0)

# Monitoring: Otomatis kirim data ke Prometheus
Instrumentator().instrument(app).expose(app)

@app.get("/")
async def root():
    return {"message": "Ticket Booking System API Ready"}

@app.post("/book")
async def book_ticket():
    # Simulasi pengerjaan tiket
    time.sleep(random.uniform(0.01, 0.05)) 
    ticket_count = redis_client.get("tickets")
    
    if ticket_count is None:
        redis_client.set("tickets", 1000)
        ticket_count = 1000
    
    if int(ticket_count) > 0:
        new_count = redis_client.decr("tickets")
        return {"status": "success", "remaining": new_count}
    else:
        raise HTTPException(status_code=400, detail="Tickets Sold Out")