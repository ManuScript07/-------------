class RecentCounter: 

    
    def __init__(self):
        self.__counter = []


    def ping(self, t: int) -> int:
        if t < 1 or t > 10**9:
            return
        self.__counter.append(t)
        while self.__counter[0] < t - 3000:
            self.__counter.pop(0)
        return len(self.__counter)
    



        