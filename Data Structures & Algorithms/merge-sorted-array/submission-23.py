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



        i = 0
        j = 0
        while i < len(nums1) and j < n:
            if nums2[j] < nums1[i]:
                nums1.insert(i, nums2[j])
                j += 1
            i += 1
        
        while j < n:
            nums1.append(nums2[j])
            j += 1
            


            
            
                    
            

        

