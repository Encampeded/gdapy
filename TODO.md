**Features to Impement:**
- Move Response parsing to endpoint_objects' Response objects
- Add GDArrayObject for 2.209's array-like objects
  - Move list-hook to general Sequence hook (for comma separated lists)
- Parse artist_links for Song objects
- Logging:
  - warn on unknown keys (name UNKNOWNKEY_32) instead of raising an error
  - warn on extra fields
- Use GDTuple for lists of set numbers of values (ex RGB values)
- Add docstrings for methods missing them
- Support setting a timezone for datetime.fromtimestamp

**General Chores:**
- GDObject.from_string() logic should probably be moved to gd_converter hooks
- List comprehensions for from_string: if input could be empty, add if object, 
  as "".split("|") returns [""] for... reasons.
- objects.py should use tuples instead of lists
- Maybe make dictionary keys ints instead of strings?
- It would be nice if common_data/saved_data were objects instead of dicts
- Fix Level enums naming catastrophe

**For the Future:**
- I actually don't love that we have two key.py files. What would be the best way to just use one?
- asyncio support
  - **__very important__**, but I really want it to be optional
  - unasync is an option, but seems wacky
  - What's painful is literally just gd_post needs to be awaited, but alas, async is like a virus
  - Honestly, generating async wouldn't be the most insane thing...?
    - It's just gd_post that needs to be async, which can be overwriten manually
    - Then, the program can iterate over all the Endpoints classes, and make every method async and await gd_post using regex
- Tests!
  - Inherit from GDObject, overwriting gd_post to return cached responses based on endpoint
  - Also some script to generate and cache said responses
- Python 3.15:
  - sentinels for EMPTY vs None would be nice, for values that are present but empty
  - frozendict for dict function arguments instead of `if argument is None` boilerplate
  - Probably early to update though, and would limit the library's flexibility...
