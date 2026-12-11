from collections import Counter, deque


# Завдання 1 
def first_uniq_char(s: str) -> int:
    counts = Counter(s)
    for i, ch in enumerate(s):
        if counts[ch] == 1:
            return i
    return -1


# Завдання 2 
class MyStack:
    def __init__(self):
        self.q = deque()

    def push(self, x: int) -> None:
        self.q.append(x)
        for _ in range(len(self.q) - 1):
            self.q.append(self.q.popleft())

    def pop(self) -> int:
        return self.q.popleft()

    def top(self) -> int:
        return self.q[0]

    def empty(self) -> bool:
        return len(self.q) == 0


# Завдання 3.1 
class RecentCounter:
    def __init__(self):
        self.q = deque()

    def ping(self, t: int) -> int:
        self.q.append(t)
        while self.q[0] < t - 3000:
            self.q.popleft()
        return len(self.q)


# Завдання 3.2 
class MyCircularDeque:
    def __init__(self, k: int):
        self.k = k
        self.data = [0] * k
        self.head = 0
        self.tail = 0
        self.size = 0

    def insertFront(self, value: int) -> bool:
        if self.isFull():
            return False
        self.head = (self.head - 1) % self.k
        self.data[self.head] = value
        self.size += 1
        return True

    def insertLast(self, value: int) -> bool:
        if self.isFull():
            return False
        self.data[self.tail] = value
        self.tail = (self.tail + 1) % self.k
        self.size += 1
        return True

    def deleteFront(self) -> bool:
        if self.isEmpty():
            return False
        self.head = (self.head + 1) % self.k
        self.size -= 1
        return True

    def deleteLast(self) -> bool:
        if self.isEmpty():
            return False
        self.tail = (self.tail - 1) % self.k
        self.size -= 1
        return True

    def getFront(self) -> int:
        if self.isEmpty():
            return -1
        return self.data[self.head]

    def getRear(self) -> int:
        if self.isEmpty():
            return -1
        return self.data[(self.tail - 1) % self.k]

    def isEmpty(self) -> bool:
        return self.size == 0

    def isFull(self) -> bool:
        return self.size == self.k


# Завдання 4 
class MyCircularQueue:
    def __init__(self, k: int):
        self.k = k
        self.data = [0] * k
        self.head = 0
        self.size = 0

    def enQueue(self, value: int) -> bool:
        if self.isFull():
            return False
        idx = (self.head + self.size) % self.k
        self.data[idx] = value
        self.size += 1
        return True

    def deQueue(self) -> bool:
        if self.isEmpty():
            return False
        self.head = (self.head + 1) % self.k
        self.size -= 1
        return True

    def Front(self) -> int:
        if self.isEmpty():
            return -1
        return self.data[self.head]

    def Rear(self) -> int:
        if self.isEmpty():
            return -1
        return self.data[(self.head + self.size - 1) % self.k]

    def isEmpty(self) -> bool:
        return self.size == 0

    def isFull(self) -> bool:
        return self.size == self.k


# Завдання 5 
def moves_to_stamp(stamp: str, target: str) -> list[int]:
    m, n = len(stamp), len(target)
    t_list = list(target)
    visited = [False] * (n - m + 1)
    res = []
    stars = 0

    def can_replace(pos: int) -> bool:
        for i in range(m):
            if t_list[pos + i] != '?' and t_list[pos + i] != stamp[i]:
                return False
        return True

    def do_replace(pos: int) -> int:
        replaced = 0
        for i in range(m):
            if t_list[pos + i] != '?':
                t_list[pos + i] = '?'
                replaced += 1
        return replaced

    while stars < n:
        done = False
        for i in range(n - m + 1):
            if not visited[i] and can_replace(i):
                stars += do_replace(i)
                visited[i] = True
                done = True
                res.append(i)
                if stars == n:
                    break
        if not done:
            return []

    return res[::-1]


# Завдання 6
def max_sliding_window(nums: list[int], k: int) -> list[int]:
    dq = deque()
    res = []
    for i, num in enumerate(nums):
        while dq and dq[0] < i - k + 1:
            dq.popleft()
        while dq and nums[dq[-1]] < num:
            dq.pop()
        dq.append(i)
        if i >= k - 1:
            res.append(nums[dq[0]])
    return res


# Завдання 7 
def constrained_subset_sum(nums: list[int], k: int) -> int:
    dq = deque()
    dp = list(nums)
    for i in range(len(nums)):
        if dq:
            dp[i] += dp[dq[0]]
        while dq and dp[i] >= dp[dq[-1]]:
            dq.pop()
        if dp[i] > 0:
            dq.append(i)
        if dq and dq[0] == i - k:
            dq.popleft()
    return max(dp)
