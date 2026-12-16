class MyHashSet:
    
    def __init__(self):

        self.my_hash= set()
        

    def add(self, key: int) -> None:
        self.my_hash.add(key)
        



    def remove(self, key: int) -> None:
        if self.contains(key):
            self.my_hash.remove(key)
        

    def contains(self, key: int) -> bool:

        return key in self.my_hash
        
        


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)