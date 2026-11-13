class Solution(object):
    def numRescueBoats(self, people, limit):
        """
        :type people: List[int]
        :type limit: int
        :rtype: int
        """
        #sorting+twopointer
        #sort from lightest to heaviest
        people.sort()
        left,right=0,len(people)-1
        boats=0
        while left<=right:
            if people[left]+people[right]>limit:
                boats+=1
                right-=1 #take the heaviest guy
            elif people[left]+people[right]<=limit: #if both the light and heavy fit take them both
                boats+=1
                left+=1
                right-=1
        return boats
