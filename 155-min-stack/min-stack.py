class MinStack(object):

    def __init__(self):
        self.stk=[]
        self.min_stk=[]
    def push(self, value):
        self.stk.append(value)
        if not self.min_stk or value<=self.min_stk[-1]:
            self.min_stk.append(value)      
    def pop(self):
        x= self.stk.pop()
        if x==self.min_stk[-1]:
            self.min_stk.pop()
    def top(self):
        return self.stk[-1]
    def getMin(self):
        return self.min_stk[-1]
