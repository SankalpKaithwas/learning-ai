from dataclasses import dataclass


for key in ["text", 42, (1, 2), frozenset({2}), [1, 2], {"a": 1}, {1, 2}, (1, [2])]:
    try:
        hash(key)
        print(type(key).__name__, "-> hashable")
    except TypeError as e:
        print(type(key).__name__, "->", e)
# hash(x) turns a value into an integer, like Java's x.hashCode().
# A tuple's hash is built from its items' hashes, so one list inside makes the whole tuple unhashable:(1, [2]).

buckets = [[] for _ in range(8)]

def put(key, value):
    bucket = buckets[hash(key) % 8]
    for pair in bucket:
        if pair[0] == key:
            pair[1] = value
            return
    bucket.append([key, value])
# In put, == checks whether the key is already there. If so, it replaces the value; otherwise it appends a new pair.

def get(key):
    for k, v in buckets[hash(key) % 8]:
        if k == key:
            return v
    return None
# get searches only one bucket, again using ==. That is why lookup is usually fast.

put(1, "one")
put(9, "nine")
put(2, "two")
# put(1,"uno")
print(buckets)
print(get(9))
# Python goes to bucket 1 % 8 = 1, then compares keys with ==. That same comparison is why
# get(9) returns "nine": 1 and 9 share a bucket, but only 9 == 9 matches.


@dataclass
class Point:
    x: int

@dataclass
class FrozenPoint:
    x: int

for cls in (Point, FrozenPoint):
    try:
        print({cls(1), cls(1)})
    except TypeError as e:
        print("Error: ", e)

# @dataclass generates __eq__, and in doing so makes the class unhashable.
# frozen=True makes objects read-only and gives them a hash, similar to a Java record.