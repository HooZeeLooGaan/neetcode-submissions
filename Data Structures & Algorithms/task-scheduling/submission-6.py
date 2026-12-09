from collections import Counter, deque

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        # Make a counter hash map
        hash_tasks = Counter(tasks)
        # print(hash_tasks)

        # Make a max heap out of the dictionary
        max_heap = []
        for item, frequency in hash_tasks.items():
            heapq.heappush(max_heap, (-frequency, item))
        
        # Initialize a queue for cooldown logic
        task_cooldown = deque()
        cpu_cycles = 0

        while max_heap or task_cooldown:
            cpu_cycles += 1
            # print(max_heap, task_cooldown)
            # Pull item from the queue is queue is not empty add the head to heap
            if task_cooldown:
                queue_task = task_cooldown.popleft()
                if queue_task:
                    heapq.heappush(max_heap, queue_task)

            # Consume max element from heap
            if max_heap:
                frequency, task = heapq.heappop(max_heap)
                frequency += 1
                if frequency < 0:
                    task_cooldown.extend([None] * abs(len(task_cooldown) - n))
                    task_cooldown.append((frequency, task))

        return cpu_cycles
            