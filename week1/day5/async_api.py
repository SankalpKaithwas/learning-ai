import asyncio
import time

from fastapi import FastAPI

app = FastAPI()


@app.get("/async-wait")
async def async_wait():
    await asyncio.sleep(1)
    return {"kind": "async-wait"}


@app.get("/sync-wait")
def sync_wait():
    time.sleep(1)
    return {"kind": "sync-wait"}


@app.get("/async-blocking")
async def async_blocking():
    time.sleep(1)
    return {"kind": "async-blocking"}

# Each endpoint pretends to do one second of waiting, like a slow API or database call, and returns a small dict.
# /async-wait is async def and uses await asyncio.sleep(1), so it hands control back to the event loop while waiting.
# /sync-wait is a plain def with time.sleep(1). It blocks, but FastAPI runs it in a worker thread.
# /async-blocking is the trap: an async def that calls the blocking time.sleep(1)

# • async def endpoints run on the event loop. They're fast as long as they only await.
# • Plain def endpoints are automatically run in a thread pool, so a blocking call in one only blocks its own thread.
#   The default pool has about 40 threads(sync-wait).