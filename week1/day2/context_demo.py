# A context manager is anything that runs setup code, then your block, then cleanup code, with the cleanup guaranteed.
import time
from contextlib import contextmanager


@contextmanager
def timer(label):
    start = time.perf_counter()
    try:
        yield
    finally:
        elapsed = time.perf_counter() - start
        print(f"{label} took {elapsed:.3f} seconds")


with timer("counting"):
    total = 0
    for i in range(1_000_000):
        total += i
    # raise ValueError("Boom")
print(total)

# import time loads Python's time module. time.perf_counter() returns a high-precision timestamp in seconds.
# @contextmanager is a decorator from contextlib. It turns a function with a yield into something you can use after with.
# start = ... is the setup. It runs when the with block begins.
# yield pauses the function and runs the body of your with block. When the block ends, execution resumes after yield.
# finally: is the cleanup. It runs even if the block raised an error, which is the same guarantee try-with-resources gives you.
# {elapsed:.3f} formats a number to 3 decimal places inside an f-string.
# 1_000_000 is just one million. Underscores in numbers are for readability and Python ignores them.

"""
refer day5/async_http

Also finally blocks executes first without printing anything to console then last call to with happens and
 then we get the finally blocks output in the console. 
"""
