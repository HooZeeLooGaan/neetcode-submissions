class ListNode:
    def __init__(self, val: str):
        self.val: str = val
        self.next: Optional[ListNode] = None        
        self.prev: Optional[ListNode] = None

class BrowserHistory:
    def __init__(self, homepage: str):
        self.browser_history = self.current_site = ListNode(homepage)

    def visit(self, url: str) -> None:
        if(self.current_site.next != None):
            self.current_site.next.prev = None
            self.current_site.next = None
        self.current_site.next = ListNode(url)
        self.current_site.next.prev = self.current_site
        self.current_site = self.current_site.next
        return

    def back(self, steps: int) -> str:
        while steps > 0 and self.current_site.prev != None:
            self.current_site = self.current_site.prev
            steps -= 1
        return self.current_site.val
        

    def forward(self, steps: int) -> str:
        while steps > 0 and self.current_site.next != None:
            self.current_site = self.current_site.next
            steps -= 1
        return self.current_site.val
        


# Your BrowserHistory object will be instantiated and called as such:
# obj = BrowserHistory(homepage)
# obj.visit(url)
# param_2 = obj.back(steps)
# param_3 = obj.forward(steps)