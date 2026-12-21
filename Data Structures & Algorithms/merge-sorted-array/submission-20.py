class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """

        if len(nums1) - n == 0:
            for _ in range(n):
                nums1.pop()
            for num in nums2:
                nums1.append(num)
            return

        

    
        for _ in range(n):
            nums1.pop()



        for i in range(n):

            for j in range(len(nums1)):
                if nums2[i] <= nums1[j]:
                    nums1.insert(j, nums2[i])
                    break
                if j == len(nums1) - 1:
                    nums1.append(nums2[i])
                
            
            
                    
            

        

