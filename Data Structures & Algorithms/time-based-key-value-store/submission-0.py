class TimeMap:

    def __init__(self):
        self.mood = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.mood[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        moods = self.mood[key]
        l, r = 0, len(moods) - 1
        res = ""

        while l <= r:
            m = (l + r)//2
            ts = moods[m][0]
            tm = moods[m][1]

            if ts == timestamp:
                return tm
            elif ts < timestamp:
                res = tm
                l = m + 1
            else:
                r = m - 1
                
        return res

