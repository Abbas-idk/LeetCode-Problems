class Solution:
    def timeRequiredToBuy(self, tickets: list[int], k: int) -> int:
        n = len(tickets)
        # queue with all persons
        q = deque(range(n))
        # Logic
        time = 0
        while tickets[k] > 0:
            tickets[q[0]] -= 1 # give ticket 
            time += 1
            x = q.popleft() # remove from queue
            if tickets[x] > 0: # still need more tickets?
                q.append(x) # add at the end of queue again
        return time