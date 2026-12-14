# building a tiny hash table
from dataclasses import dataclass


print("abc:", hash("abc"))
print("42:", hash(42))
print("1 vs 1.0:", hash(1) == hash(1.0))
print("1, 2: ", hash((1, 2)))

# hash(...) returns an integer for any hashable object. For small ints, it's the number itself.
# hash(1) == hash(1.0) is True because 1 == 1.0, which is the contract in action.
# hash(1) == hash(1.0): since 1 == 1.0, their hashes must match. This is the same contract as Java's equals/hashCode.
try:
    hash([1, 2]) # hash([1, 2]) raises the TypeError, also PyCharm warns us for the same
except TypeError as error:
    print(error) # unhashable type: 'list'

BUCKET_COUNT = 8
buckets = [[] for _ in range(BUCKET_COUNT)]
print(buckets)  # creating a list of empty lists
# buckets = [[] for _ in range(8)] builds a list of 8 empty lists.
# Creating each list separately in a comprehension matters.
# ([[]] * 8 would repeat the same list 8 times, a famous Python trap.)

def put(key, value):
    index = hash(key) % BUCKET_COUNT
    buckets[index].append((key, value))
# hash(key) % 8 picks a bucket number from 0 to 7 OR
# hash(key) % BUCKET_COUNT turns any hash into an index from 0 to 7. It uses the remainder operator %.

def get(key):
    index = hash(key) % BUCKET_COUNT
    for stored_key, value in buckets[index]:
        if stored_key == key:
            return value
    raise KeyError(key)
# put stores the (key, value) pair in that bucket. get goes straight to the right bucket,
# then scans only that short list, comparing keys with ==. That's the collision handling.

for number, fruit in enumerate(["apple", "banana", "cherry", "mango", "kiwi",
                                "plum","papaya", "guava", "orange", "strawberry","strawberry"]):
    put(fruit, number)

for index, bucket in enumerate(buckets):
    print(index, bucket)

print(get("cherry"))


@dataclass(frozen=True)
class Product:
    name: str
    price: float

# without dataclass(frozen=True) below steps give - TypeError: unhashable type: 'Product'
print(hash(Product("Laptop", 1000)))
# @dataclass generates __eq__, and in doing so makes the class unhashable.
# frozen=True makes objects read-only and gives them a hash, similar to a Java record.


# Storing hashes in a file. - A string hash saved today won't match the one computed in the next run.
# For a stable fingerprint, use hashlib.sha256. SO DON'T store hashes in a file.
# Java differs here: String.hashCode() gives the same result on every run. so its possible to store hashes in java