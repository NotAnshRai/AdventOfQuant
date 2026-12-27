def strategy(x, bids):
  n = len(bids)
  if n == 0:
    return 1
  b = bids[-1]
  if b == n and 32 <= b <= 33 and x >= 38:
    return b + 2
  if b < x:
    return b + 1
  if b >= 99:
    return 0
  if b <= n + 1:
    cap = 52 + 12 * x // 25
    if x <= 14:
      cap = 48
    elif x <= 26:
      cap = 49
    elif x <= 34:
      cap = 64
    elif x <= 44:
      cap = 66
    return b + 1 if b < cap else 0
  last = bids[-2] if n >= 2 else 0
  d = b - last
  if last == n - 1:
    if n <= 2:
      return b + 1 if b < 47 or 7 * (b - x) < 100 - b else 0
    return b + 1 if b < 45 or 5 * (b - x) < 100 - b else 0
  if d == 1:
    if bids[1] == b - n + 2:
      return b + 1 if b < 49 or 3 * (b - x) < 100 - b else 0
    return b + 1 if b < 44 or 6 * (b - x) < 100 - b else 0
  if d > 35 and b >= 45:
    return 0
  if n >= 5:
    prev = bids[-3] - bids[-4]
    older = bids[-5] - (bids[-6] if n >= 6 else 0)
    if d < prev and prev == older:
      return 0
  return b + 1
