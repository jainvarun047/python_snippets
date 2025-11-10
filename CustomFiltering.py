class Custom:
    def __init__(self, text,filters : list):
        self.text = text
        self.filters = list(filters)
    def __str__(self):
        return self.text

class Runner:
    customList = []
    filterDict = dict()

    def addToCustomList(self, c : Custom):
        for f in c.filters:
            if f not in self.filterDict:
                self.filterDict[f]=list()
            self.filterDict[f].append(c)

    def filterCustoms(self, inputFilters:list) -> list[Custom]:
        if len(inputFilters) == 0:
            return self.customList
        
        maxLenFilter = inputFilters[0]
        for f in inputFilters:
            if len(self.filterDict[f]) > len(self.filterDict[maxLenFilter]):
                maxLenFilter = f
        return self.filterDict[maxLenFilter]




if __name__ == '__main__':
    r = Runner()
    r.addToCustomList(Custom("one",[1,2]))
    r.addToCustomList(Custom("two",[2]))
    r.addToCustomList(Custom("threee",[3,1,2]))
    for c in r.filterCustoms([1]):
        print(c.text)
    
    # for c in r.filterCustoms([2]):
    #     print(c.text)
    
    # for c in r.filterCustoms([1]):
    #     print(c.text)