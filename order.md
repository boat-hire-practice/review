# Order refund
Allowed to change: src/refund.py, tests/test_refund.py

Create `src/refund.py`. It reads {"price": ..., "days": ...} as JSON: what was paid for a booking, in cents, and how many whole days before the hire it is cancelled. It prints as JSON what the customer gets back, in cents. Seven days or more before the hire: the whole price. Two to six days before: half the price, rounded down to whole cents. Less than two days before: nothing. Write tests for it in `tests/test_refund.py`.
