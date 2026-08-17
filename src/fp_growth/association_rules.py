from itertools import combinations


def generate_rules(patterns, num_transactions,
                   min_confidence=0.0,
                   min_lift=0.0):
    """
    Sinh Association Rules từ Frequent Itemsets.

    patterns:
        Dictionary dạng:
        {
            ('A',): 4,
            ('B',): 4,
            ('A', 'B'): 3
        }

    num_transactions:
        Tổng số transaction.

    min_confidence:
        Confidence tối thiểu.

    min_lift:
        Lift tối thiểu.
    """

    rules = []

    # Duyệt từng frequent itemset
    for itemset, itemset_count in patterns.items():

        # Itemset chỉ có 1 item thì không thể tạo rule
        if len(itemset) < 2:
            continue

        itemset = tuple(itemset)

        # Sinh tất cả các tập con khác rỗng
        # và không được bằng toàn bộ itemset
        for r in range(1, len(itemset)):

            for antecedent in combinations(itemset, r):

                antecedent = tuple(sorted(antecedent))

                # Phần bên phải của rule
                consequent = tuple(
                    sorted(
                        set(itemset) -
                        set(antecedent)
                    )
                )

                # Không tìm thấy support của antecedent
                if antecedent not in patterns:
                    continue

                # Support count
                antecedent_count = patterns[antecedent]
                consequent_count = patterns.get(
                    consequent,
                    0
                )

                # -------------------------
                # Support
                # -------------------------

                support = (
                    itemset_count /
                    num_transactions
                )

                # -------------------------
                # Confidence
                # -------------------------

                confidence = (
                    itemset_count /
                    antecedent_count
                )

                # -------------------------
                # Lift
                # -------------------------

                if consequent_count == 0:
                    continue

                consequent_support = (
                    consequent_count /
                    num_transactions
                )

                lift = (
                    confidence /
                    consequent_support
                )

                # -------------------------
                # Filter
                # -------------------------

                if confidence < min_confidence:
                    continue

                if lift < min_lift:
                    continue

                rules.append({
                    "antecedent": antecedent,
                    "consequent": consequent,
                    "support": support,
                    "confidence": confidence,
                    "lift": lift
                })

    return rules