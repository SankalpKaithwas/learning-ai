## Week 1, Day 1 (venv, Git, Python basics)

- **Built:** venv + GitHub repo, then practice scripts on variables, lists, dicts, sets, loops, comprehensions, string handling, word counting, and file reading.
 Mixing text and numbers, Functions.
- **Broke:**
  - PyCharm couldn't find `python.exe` after I renamed the folder, because the run configuration still had the old path.
  - My vowel filter let every letter through because I wrapped the condition in extra `[]`.
- **Learned:**
  - After renaming a project folder, recreate the `.venv` and delete the old run configuration.
  - Any non-empty list is truthy, even `[False]`, so never put brackets around a condition. Non-empty lists e.g., [1], [0], [[]]
  - Python is stricter than Java: `list.remove()` and `dict["missing"]` raise errors, where Java quietly returns false or null.
  - Float in Python is Java's Double.
  - Type casting.
  - strip() and split() methods on text.
  - Creating and calling Functions
- **Next:** Day 2: classes, dataclasses, type hints,exceptions, context managers, JSON, requirements.txt, and pytest.
