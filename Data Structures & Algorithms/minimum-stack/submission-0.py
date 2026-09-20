class MinStack:

    def __init__(self):
        #to use varialbes other methods or fucntions we need to 
        self.stack=[]
        self.min_stack=[]
        self.min_value = float('inf')
        

    def push(self, val: int) -> None:
        self.stack.append(val) #inserting into stack and min stack\
        #if not values there
        if not self.min_stack:
            self.min_stack.append(val)
        
        else:
            current_min = min(val,self.min_stack[-1])
            self.min_stack.append(current_min)
            
        

    def pop(self) -> None:
        self.stack.pop()
        self.min_stack.pop()
        

    def top(self) -> int:
        return self.stack[-1]
        

    def getMin(self) -> int:
        return  self.min_stack[-1]
        
