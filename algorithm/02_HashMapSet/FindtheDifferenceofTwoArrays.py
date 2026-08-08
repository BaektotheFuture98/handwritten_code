class Solution:
    def findDifference(setl, nums1: List[int], nums2:List[int]) -> List[List[int]] :
        answer =[]
        answer_1 = list(set(nums1) - set(nums2))
        answer_2 = list(set(nums2) - set(nums1))
        answer.append(answer_1)
        answer.append(answer_2)
        return answer