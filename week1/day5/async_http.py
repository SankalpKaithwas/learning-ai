import asyncio
import time

import httpx

BASE_URL = "https://jsonplaceholder.typicode.com"


def fetch_sync(ids):
    results = []
    with httpx.Client(timeout=10) as client:
        for todo_id in ids:
            response = client.get(f"{BASE_URL}/todos/{todo_id}")
            response.raise_for_status()
            results.append(response.json()["title"])
    return results


async def fetch_async(ids):
    async with httpx.AsyncClient(timeout=10) as client:
        tasks = [client.get(f"{BASE_URL}/todos/{todo_id}") for todo_id in ids]
        # each client.get() returns a coroutine; gather runs them concurrently
        responses = await asyncio.gather(*tasks)
        # gather expects separate awaitables as separate arguments, not one list
    for response in responses:
        response.raise_for_status()
    return [response.json()["title"] for response in responses]

# httpx.Client(timeout=10) inside with is a reusable client, a context manager that closes itself when the block ends.(day2)
# The sync loop makes one request, waits for the answer, then makes the next, like the await fetch("A") one-by-one version.
# async with httpx.AsyncClient(...) is the async form of with. The async is needed because setting up and
# closing the client may itself involve waiting.
# client.get(...) on the async client returns a coroutine, so the list comprehension builds 10 paused
# requests without sending any yet.
# await asyncio.gather(*tasks) runs them all together. The * unpacks the list into separate arguments,
# like ** unpacking a dict into keyword arguments, so it's the same as gather(task1, task2, ...). The
# results come back as a list in the same order.
# The last comparison checks that both versions found the same titles, which holds because
# gather keeps the order - print(sync_titles == async_titles).
# gather expects separate awaitables as separate arguments, not one list. That's what *tasks
# does: it unpacks the list into individual arguments.

list_ids = list(range(1, 11))

start = time.perf_counter()
sync_titles = fetch_sync(list_ids)
print(f"sync: {time.perf_counter() - start:.2f} s")

start = time.perf_counter()
async_titles = asyncio.run(fetch_async(list_ids))
print(f"async: {time.perf_counter() - start:.2f} s")

print(sync_titles == async_titles)
