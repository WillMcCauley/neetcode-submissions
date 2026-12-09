from collections import deque
from typing import List


class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        dependents = [[] for _ in range(numCourses)]
        remaining = [0] * numCourses

        for course, prerequisite in prerequisites:
            dependents[prerequisite].append(course)
            remaining[course] += 1

        ready = deque(course for course in range(numCourses) if remaining[course] == 0)
        completed = 0

        while ready:
            prerequisite = ready.popleft()
            completed += 1

            for course in dependents[prerequisite]:
                remaining[course] -= 1
                if remaining[course] == 0:
                    ready.append(course)

        return completed == numCourses