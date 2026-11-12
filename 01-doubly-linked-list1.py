class Dlistnode():
    def __init__(self, data=None):
        self.data = data
        self.llink = None
        self.rlink = None




class DoubleLinkedList():
    def __init__(self):
        self.head = Dlistnode()

        self.head.rlink=self.head
        self.head.llink=self.head

    def insert(self, before, data):
        newnode = Dlistnode(data)

        newnode.llink = before
        newnode.rlink = before.rlink
        before.rlink.llink = newnode
        before.rlink = newnode

        return newnode

    def delete(self, removed):
        if removed == self.head:
            return
        removed.llink.rlink = removed.rlink
        removed.rlink.llink = removed.llink

    def print(self):
        p = self.head.rlink

        while p != self.head:
            print(p.data)
            p=p.rlink
        print()


l = DoubleLinkedList()
n1 =l.insert(l.head, 10)
n2 = l.insert(n1, 20)
n3 = l.insert(n2, 30)
l.print()
l.delete(n2)
l.print()