class Solution(object):
    def findMedianSortedArrays(nums1, nums2):
        mer_arr = nums1 + nums2
        median = 0
        if len(mer_arr)%2==0:
            ele = int(len(mer_arr)/2)
            median = (mer_arr[ele-1]+mer_arr[ele])/2
        else:
            median =  (mer_arr[(len(mer_arr)+1)/2])
        print(median)
        return median
Solution.findMedianSortedArrays([1,2],[3,4])