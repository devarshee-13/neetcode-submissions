import heapq

class KthLargest:

    def __init__(self, k : int, nums: List[int]):
        self.k = k
        self.minheap = nums                 # S = O(n)
        heapq.heapify(self.minheap)         # T = O(n) S=O(1)             
        while len(self.minheap) > self.k:
            heapq.heappop(self.minheap)         #T = O((n-k) * log n)
    
    def add(self, val:int)->int:
        heapq.heappush(self.minheap, val)    # only for 1 run of add(): T = O(lg k+1); k+1 since heap has k+1 elements after adding val and solves edge case for k = 0                  # S = O(k+1)
        if len(self.minheap) > self.k:
            heapq.heappop(self.minheap)      # T = O(lg k+1)
        return self.minheap[0]              # T = O(1)

        #total T = init() + m* add()
                # = O((n-k) log n) + m * O(log (k+1))
                # = O((n-k)log n + m log(k+1))
        # total S = O(max(n,k))