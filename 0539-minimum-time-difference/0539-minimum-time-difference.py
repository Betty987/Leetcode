class Solution(object):
    def findMinDifference(self, timePoints):
        """
        :type timePoints: List[str]
        :rtype: int
        """
        best=float('inf')
        minute_array=[]
        def tomin(time):
            split_time=time.split(":") #["hr","min"]
            return int(split_time[0])*60+int(split_time[1])
        for time in timePoints:
            minute_array.append(tomin(time))
        minute_array.sort()
        for i in range(len(minute_array)-1):
            diff=abs(minute_array[i]-minute_array[i+1])
            if diff<best:
                best=diff
        return min(best,minute_array[0] + 1440 - minute_array[-1])




