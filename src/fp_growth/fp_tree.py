from fp_node import FPNode


class FPTree:

    def __init__(self):
        # Root của FP-Tree
        self.root = FPNode(
            item=None,
            count=0,
            parent=None
        )

        # Header Table
        # item -> [frequency, first_node]
        self.header_table = {}

    def build_header_table(self, transactions, min_support=0):

        frequency = {}

        transaction_count = len(transactions)

        # Đếm frequency
        for transaction in transactions:

            unique_items = set(transaction)

            for item in unique_items:

                frequency[item] = frequency.get(item, 0) + 1

        # Minimum count
        min_count = min_support * transaction_count

        # Tạo Header Table
        for item, count in frequency.items():

            if count >= min_count:

                self.header_table[item] = {
                    "count": count,
                    "node_link": None
                }
    def sort_transaction(self, transaction):
        """
        Sắp xếp transaction theo frequency giảm dần.
        Chỉ giữ các item xuất hiện trong Header Table.
        """

        frequent_items = [
            item for item in transaction
            if item in self.header_table
        ]

        frequent_items.sort(
            key=lambda item: self.header_table[item]["count"],
            reverse=True
        )

        return frequent_items

    def insert_transaction(self, transaction):
        """
        Chèn một transaction đã được sắp xếp
        vào FP-Tree.
        """

        current_node = self.root

        for item in transaction:

            # Nếu item đã tồn tại trong children
            if item in current_node.children:

                child = current_node.children[item]

                child.increment()

            # Nếu chưa tồn tại
            else:

                child = current_node.add_child(item)

                child.increment()

                # Cập nhật node link
                self.update_node_link(
                    item,
                    child
                )

            current_node = child

    def update_node_link(self, item, node):
        """
        Nối node mới vào chuỗi node_link
        của cùng một item.
        """

        header_node = self.header_table[item]["node_link"]

        # Đây là node đầu tiên của item
        if header_node is None:

            self.header_table[item]["node_link"] = node

        else:

            current = header_node

            # Đi đến node cuối cùng
            while current.node_link is not None:

                current = current.node_link

            # Nối node mới
            current.node_link = node

    def build_tree(self, transactions):
        """
        Xây FP-Tree từ danh sách transaction.
        """

        for transaction in transactions:

            sorted_transaction = self.sort_transaction(
                transaction
            )

            if sorted_transaction:

                self.insert_transaction(
                    sorted_transaction
                )

    def print_tree(self, node=None, level=0):

        if node is None:
            node = self.root

        if node.item is not None:

            print(
                "  " * level
                + f"{node.item}:{node.count}"
            )

        for child in node.children.values():

            self.print_tree(
                child,
                level + 1
            )

    def get_prefix_path(self, node):
        """
        Lấy đường đi từ node hiện tại ngược về ROOT.
        Không bao gồm chính node hiện tại.
        """

        path = []

        parent = node.parent

        while parent is not None and parent.item is not None:

            path.append(parent.item)

            parent = parent.parent

        # Đảo ngược để có thứ tự từ ROOT -> node
        path.reverse()

        return path

    def get_conditional_pattern_base(self, item):

        pattern_base = []

        # Lấy node đầu tiên của item
        node = self.header_table[item]["node_link"]

        # Duyệt qua toàn bộ node cùng item
        while node is not None:

            path = self.get_prefix_path(node)

            if path:

                pattern_base.append(
                    (path, node.count)
                )

            node = node.node_link

        return pattern_base

    def build_conditional_tree(self, pattern_base, min_count=1):
        """
        Xây Conditional FP-Tree từ Conditional Pattern Base.

        pattern_base:
            [
                (["A", "B"], 2),
                (["A"], 1),
                (["B"], 1)
            ]
        """

        # ==========================
        # 1. Đếm frequency
        # ==========================

        frequency = {}

        for path, count in pattern_base:

            for item in path:

                frequency[item] = \
                    frequency.get(item, 0) + count


        # ==========================
        # 2. Lọc frequent items
        # ==========================

        filtered_frequency = {}

        for item, count in frequency.items():

            if count >= min_count:

                filtered_frequency[item] = count


        # ==========================
        # 3. Tạo Conditional Tree
        # ==========================

        conditional_tree = FPTree()

        # Tạo Header Table
        for item, count in filtered_frequency.items():

            conditional_tree.header_table[item] = {
                "count": count,
                "node_link": None
            }


        # ==========================
        # 4. Chèn các path
        # ==========================

        for path, count in pattern_base:

            filtered_path = [
                item for item in path
                if item in filtered_frequency
            ]

            # Sắp xếp theo frequency giảm dần
            filtered_path.sort(
                key=lambda item:
                filtered_frequency[item],
                reverse=True
            )


            if not filtered_path:
                continue


            # Chèn path
            current_node = conditional_tree.root

            for item in filtered_path:

                if item in current_node.children:

                    child = current_node.children[item]

                    child.increment(count)

                else:

                    child = current_node.add_child(item)

                    child.increment(count)

                    conditional_tree.update_node_link(
                        item,
                        child
                    )

                current_node = child


        return conditional_tree

    def mine_patterns(self, min_count=1, suffix=None):
        """
        Khai phá frequent itemsets bằng FP-Growth.

        min_count:
            Minimum support count.

        suffix:
            Item/itemset đang được khai phá.
        """

        if suffix is None:
            suffix = []

        patterns = {}

        # Duyệt các item trong Header Table
        items = sorted(
            self.header_table.keys(),
            key=lambda item:
            self.header_table[item]["count"]
        )

        # Xét từng item từ ít phổ biến đến phổ biến
        for item in items:

            item_count = self.header_table[item]["count"]

            # Nếu không đạt minimum support
            if item_count < min_count:
                continue

            # Tạo pattern mới
            new_pattern = suffix + [item]

            patterns[
                tuple(sorted(new_pattern))
            ] = item_count

            # =================================
            # Lấy Conditional Pattern Base
            # =================================

            pattern_base = \
                self.get_conditional_pattern_base(item)

            # Nếu không có prefix path
            if not pattern_base:
                continue

            # =================================
            # Xây Conditional FP-Tree
            # =================================

            conditional_tree = \
                self.build_conditional_tree(
                    pattern_base,
                    min_count
                )

            # =================================
            # Nếu cây điều kiện không rỗng
            # =================================

            if conditional_tree.header_table:

                # Khai phá tiếp bằng đệ quy
                conditional_patterns = \
                    conditional_tree.mine_patterns(
                        min_count,
                        new_pattern
                    )

                patterns.update(
                    conditional_patterns
                )

        return patterns