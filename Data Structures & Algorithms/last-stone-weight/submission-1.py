import heapq
class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        stones.sort()

        while stones:
            if len(stones) == 1:
                return stones[0]
            elif stones[-1] == stones[-2]:
                del stones[-1]
                del stones[-1]
                print(stones)
                stones.sort()
            else:
                stones[-1] = stones[-1] - stones[-2]
                del stones[-2]
                print(stones)
                stones.sort()


        if not stones:
                return 0

            