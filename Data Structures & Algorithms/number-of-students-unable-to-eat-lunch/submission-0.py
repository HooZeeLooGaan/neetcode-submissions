from collections import deque
class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        students = deque(students)
        deadlock = 0

        sandwiches = sandwiches[::-1]

        while sandwiches and deadlock < len(students):
            print(sandwiches, students)
            student = students.popleft()

            if sandwiches[-1] == student:
                deadlock = 0
                sandwiches.pop()
            
            else:
                deadlock += 1
                students.append(student)
                
        return len(sandwiches)