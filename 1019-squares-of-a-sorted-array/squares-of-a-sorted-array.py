class Solution(object):
    def sortedSquares(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        neg= []
        pos = []
        n = len(nums)
        for i in nums:
            if i<0:
                neg.append(i)
            else:
                pos.append(i)
                
            #no neg no
        if len(neg) == 0:
            return [i*i for i in pos]

            #no pos no
        if len(pos) == 0:
            res = [i*i for i in neg][::-1]

            # both exist
        neg = [i*i for i in neg][::-1]
        pos = [i*i for i in pos]
        res = []
            
        i = j = 0
        while i<len(neg) and j<len(pos):
            if neg[i]<pos[j]:
                res.append(neg[i])
                i+=1
            else:
                res.append(pos[j])
                j+=1
        while i<len(neg):
            res.append(neg[i])
            i+=1
        while j<len(pos):
            res.append(pos[j])
            j+=1
        return res                
                   