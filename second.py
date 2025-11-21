from collections import deque

def is_palindrome(text: str) -> bool:

    normalized = "".join(ch.lower() for ch in text if ch.isalnum())

    dq = deque(normalized)

    while len(dq) > 1:
        left = dq.popleft()
        right = dq.pop()
        
        if left != right:
            return False

    return True


test_strings = [
    "Never odd or even",
    "Hello world",
    "12321"
]

for s in test_strings:
    print(s, "->", is_palindrome(s))
