class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        buckets = 0
        last_bucket = -2 
        
        for i in range(n):
            if hamsters[i] == 'H':
                if last_bucket == i - 1:
                    continue
                if i + 1 < n and hamsters[i + 1] == '.':
                    buckets += 1
                    last_bucket = i + 1
                elif i - 1 >= 0 and hamsters[i - 1] == '.':
                    buckets += 1
                    last_bucket = i - 1
                else:
                    return -1
                    
        return buckets
