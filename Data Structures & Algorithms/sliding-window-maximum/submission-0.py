class Solution:
    def maxSlidingWindow(self, nums, k):
        heap = []  # (-value, index), since heapq is a min-heap
        result = []

        for r, num in enumerate(nums):
            heapq.heappush(heap, (-num, r))

            if r >= k - 1:
                # Discard maximums that are outside the window
                while heap[0][1] <= r - k:
                    heapq.heappop(heap)
                result.append(-heap[0][0])

        return result