class Solution:
    def trap(self, height: List[int]) -> int:
        res = 0
        
        maxHeight = 0
        water = []

        for i, h in enumerate(height):    
            if h >= maxHeight:
                water.append(0)
                maxHeight = h
            else:
                water.append(maxHeight - h)
            # print(f'h {h}')
            # print(f'maxHeight {maxHeight}')
            # print(f'water {water}')

        maxHeight = 0
        for i in range(len(height)-1, -1, -1):
            h = height[i]
            if h >= maxHeight:
                maxHeight = h
            if water[i] + h > maxHeight:
                water[i] = maxHeight - h
            # print(f'h {h}')
            # print(f'maxHeight {maxHeight}')
            # print(f'water {water}')

        return sum(water)