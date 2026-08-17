class FPNode:

    def __init__(self, item=None, count=0, parent=None):
        self.item = item
        self.count = count
        self.parent = parent
        self.children = {}
        self.node_link = None

    def increment(self, count=1):
        self.count += count

    def add_child(self, item):
        child = FPNode(
            item=item,
            count=0,
            parent=self
        )

        self.children[item] = child

        return child