# 길이가 정확히 K인 연속 부분 배열 중 평균이 가장 큰 값을 찾는 문제
# 시간 초과
class Solution:
    def findMaxAverage(self, nums: List[int], k: int) -> float:
        max_nums = sum(nums[:k])
        nums_len = len(nums)-k+1
        
        for i in range(0,nums_len): 
            # i부터 i+k까지의 합을 루프마다 계산
            sum_i = sum(nums[i:i+k])
            if max_nums < sum_i : 
                max_nums = sum_i

        return max_nums/k
    
class Solution:
    def findMaxAverage(self, nums: List[int], k: int) -> float:
        # 1. 첫 k개 원소의 합으로 current_sum과 max_sum 초기화
        current_sum = sum(nums[:k])
        max_sum = current_sum
        
        # 2. k번째 원소부터 끝까지 이동
        for i in range(k, len(nums)):
            # '이전 current_sum'에 새 값(nums[i])을 더하고, 빠지는 값(nums[i-k])을 뺌
            current_sum += nums[i] - nums[i - k]
            
            # 최댓값 갱신
            if current_sum > max_sum:
                max_sum = current_sum
                
        return max_sum / k