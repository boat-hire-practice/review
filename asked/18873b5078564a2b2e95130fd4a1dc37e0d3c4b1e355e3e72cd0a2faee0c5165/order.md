# Order late-fee
Allowed to change: src/late.py, tests/test_late.py

Create `src/late.py` with a function `late(boat, hours)`. Every late hour costs the full hourly price of the boat, from `HOUR` in `src/hire.py`. The program reads a question as JSON, for example {"boat": "rowing", "hours": 2}, and prints the amount in cents as JSON. Write tests for it in `tests/test_late.py`.
