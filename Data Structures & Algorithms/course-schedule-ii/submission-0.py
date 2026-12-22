from collections import defaultdict, deque

class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        indegrees = [0] * numCourses
        graph = defaultdict(list)

        for course, prereq in prerequisites:
            graph[prereq].append(course)
            indegrees[course] += 1

        result = []
     
        # add all courses with 0 prereqs to the queue
        q = deque([course for course, degree in enumerate(indegrees) if degree == 0])

        while q:
            current = q.popleft()
            result.append(current)
            for dependent in graph[current]:
                # for every direct dependent course, subract 1 from indegrees
                # and add the dependent course to the queue if indegrees is 0
                indegrees[dependent] -= 1
                if indegrees[dependent] == 0:
                    q.append(dependent)
        
        # queue is finished, so if every course is added return the result,
        # otherwise we have an invalid graph
        if len(result) == numCourses:
            return result
        else:
            return []