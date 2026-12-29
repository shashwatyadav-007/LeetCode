class Solution:
    def countStudents(self, students: list[int], sandwiches: list[int]) -> int:
        students=deque(students)
        sandwitches=deque(sandwiches)
        count=0
        while students:
            if students[0]==sandwitches[0]:
                students.popleft()
                sandwitches.popleft()
                count=0
            else:
                students.append(students.popleft())
                count+=1
            if count==len(students):
                break
        return len(students)
