class ListNode:
    def __init__(self, key):
        self.key = key
        self.next = None
class MyHashSet:

    def __init__(self):
        self.set = [ListNode(0) for i in range(10**4)] 
        # 10000 buckets where it begins at list node(0)

    def add(self, key: int) -> None:
        index = key % len(self.set) # length of the hash set
        cur = self.set[index] # go to the buck which you obtain the head of a signgle chain

        while cur.next:
            if cur.next.key == key: # compares next current key with key you are tyring to 
                return
            cur = cur.next # you are now at the last list node after the loop ends
        cur.next = ListNode(key) # the next of the last list node is where the new key is inserted

    def remove(self, key: int) -> None:
        index = key % len(self.set)
        cur = self.set[index]

        while cur.next:
            if cur.next.key == key:
                cur.next = cur.next.next  
                return # return instantly
            cur = cur.next 
       

    def contains(self, key: int) -> bool:
        index = key % len(self.set)
        cur = self.set[index]

        while cur.next:
            if cur.next.key == key:
               return True
            cur = cur.next 
        return False


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)