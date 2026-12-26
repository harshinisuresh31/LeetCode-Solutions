class Solution(object):
    def toggleLightBulbs(self, bulbs):
        box = []
        for i in range(len(bulbs)):
            if bulbs[i] in box:
                box.remove(bulbs[i])
            else:
                box.append(bulbs[i])
        return sorted(box)