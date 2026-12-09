from collections import deque
from typing import List


class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        indegree = {char: 0 for word in words for char in word}
        graph = {char: set() for char in indegree}

        for i in range(1, len(words)):
            first, second = words[i - 1], words[i]

            for a, b in zip(first, second):
                if a == b:
                    continue

                if b not in graph[a]:
                    graph[a].add(b)
                    indegree[b] += 1
                break
            else:
                if len(first) > len(second):
                    return ""

        ready = deque(char for char in indegree if indegree[char] == 0)
        order = []

        while ready:
            char = ready.popleft()
            order.append(char)

            for neighbor in graph[char]:
                indegree[neighbor] -= 1
                if indegree[neighbor] == 0:
                    ready.append(neighbor)

        return "".join(order) if len(order) == len(indegree) else ""