import asyncio
import time


async def fetch(name, delay):
    print(f"{name} : start")
    await asyncio.sleep(delay)
    # time.sleep(delay) # sleep for 'delay' seconds - called a 'normal blocking sleep'
    print(f"{name} done after {delay}s")
    return name

# async def fetch(...) defines a coroutine function. Calling it doesn't run the body. It returns a coroutine
# object, a paused piece of work that something else has to run or await.
# await asyncio.sleep(delay) is where the magic is: the function pauses here and hands control back to the
# event loop, which can run other tasks until the 2 seconds pass. It stands in
# for "waiting on a network call".
# *** await is only allowed inside an async def.
# time.sleep() blocks the whole thread, and the event loop runs on that thread.
# While it sleeps(time.sleep()), the loop can't switch to B or C, so each coroutine runs from start to finish
# before the next one begins.
# With await asyncio.sleep(), the coroutine gives control back and says "wake me in 2 seconds". - 'start' prints
# and then waits for 2 seconds and then prints 'done' all together fo every fetch call.
# biggest async mistake:- One blocking call (time.sleep(delay)) inside async code freezes everything.
# *** In FastAPI, if an async def endpoint calls time.sleep(5) or the regular requests.get(...), the server
# can't answer any other client during those 5 seconds.
"""
IMPORTANT:
# Calling an async def function doesn't run its body. It returns a coroutine object, a paused job that hasn't started.
# Without await (fetch("A", 2)), nothing ever starts it, so the body for A never ran. Look at your output: A: start never printed, and
 the whole function took about 4 seconds instead of 6, because task A was skipped entirely.
# await is what actually runs the coroutine and waits for its result. When we used gather, it started the coroutines for us.
"""


async def run_one_by_one():
    start = time.perf_counter()
    await fetch("A", 2)
    # fetch("A", 2)
    await fetch("B", 2)
    await fetch("C", 2)
    print(f"one by one took {time.perf_counter() - start:.1f}s")

# await fetch("A", 2) followed by await fetch("B", 2) means "wait for A completely, then
# start B". That's sequential, so about 6 seconds in total.

async def run_together():
    print("run_together started:")
    start = time.perf_counter()
    results = await asyncio.gather(fetch("A", 2), fetch("B", 2), fetch("C", 2))
    print(results)
    print(f"together took {time.perf_counter() - start:.1f}s")

# asyncio.gather(fetch("A", 2), fetch("B", 2), fetch("C", 2)) starts all three coroutines together and
# waits for all of them. It returns a list of results in the order you passed them.
# Java comparison: CompletableFuture.allOf(...).
# {time.perf_counter() - start:.1f} puts an expression inside an f-string and formats it to 1 decimal place.

asyncio.run(run_one_by_one())
asyncio.run(run_together())
# syncio.run(run_one_by_one()) starts the event loop, runs that coroutine to completion, and stops the loop.
# It's the entry point from normal code into async code, like a main.


"""
# When your code calls httpx.get(...), the whole program waits for the response, doing nothing.
 Async lets one thread switch to other work during that wait. Python does this with an event loop, which
 runs tasks and switches between them whenever one is waiting.
# Async is still one thread. Tasks take turns, switching only at await points. That's why it helps when code
is waiting (network, disk, a database) and does nothing for heavy calculation,
which keeps the thread busy the whole time. 
# ** This is where the roadmap's rule comes from: "async helps with I/O waiting, not CPU work".
"""