class StockSpanner:

    def __init__(self):
        self.stack = []

        
 
    def next(self, price: int) -> int:
        # self.stack.append(price)
        # days = 0

        
        

        days = 1
        while self.stack and self.stack[-1][0] <= price:
            days += self.stack.pop()[1]
        self.stack.append([price, days])

        if not self.stack:
            self.stack.append([price, 1])
            return 1
        return days


        
        


# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)