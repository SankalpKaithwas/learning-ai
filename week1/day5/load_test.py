import asyncio, time, httpx

URL = "http://127.0.0.1:8000"


async def hit(client, path):
    response = await client.get(f"{URL}{path}")
    response.raise_for_status()
    return response.json()


async def run(path, count):
    start = time.perf_counter()
    async with httpx.AsyncClient(timeout=60) as client:
        await asyncio.gather(*[hit(client, path) for _ in range(count)])
        print(f"{path}: {count} requests took {time.perf_counter() - start:.1f}s")


for path in ["/async-blocking"]:
    asyncio.run(run(path, 10))

# hit sends one GET with a shared client and returns the JSON.
# run fires count requests at the same time with gather and prints the total time.
# for _ in range(count) uses "_" as a throwaway variable name: it means "I need to loop count times, but
# I don't use the loop variable".
# The final loop tests the three endpoints in turn, calling asyncio.run once per endpoint, which is allowed.