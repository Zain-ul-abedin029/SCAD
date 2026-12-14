from fastapi import FastAPI
from pydantic import BaseModel
from queue import Queue
from threading import Thread
import time

app = FastAPI()

# Booking request format
class Booking(BaseModel):
    student_id: int
    seat_id: int


# Background queue
booking_queue = Queue()


# Simulated confirmation process (300 ms)
def confirm_booking(booking):
    time.sleep(0.3)
    print(f"Booking confirmed: {booking}")


# Background worker
def worker():
    while True:
        booking = booking_queue.get()

        confirm_booking(booking)

        booking_queue.task_done()


# Start worker when application starts
@app.on_event("startup")
def start_worker():
    thread = Thread(target=worker, daemon=True)
    thread.start()


# V1: Confirmation inside the request
@app.post("/v1/bookings")
def create_booking_v1(booking: Booking):
    confirm_booking(booking.dict())

    return {
        "status": "confirmed",
        "student_id": booking.student_id,
        "seat_id": booking.seat_id
    }


# V2: Confirmation through background queue
@app.post("/v2/bookings")
def create_booking_v2(booking: Booking):
    booking_queue.put(booking.dict())

    return {"status": "received"}