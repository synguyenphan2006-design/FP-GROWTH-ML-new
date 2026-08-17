import pandas as pd
import matplotlib.pyplot as plt
import os


INPUT_FILE = "data/results/performance_results.csv"
OUTPUT_DIR = "data/results/plots"


def load_results():
    """Đọc kết quả benchmark."""

    df = pd.read_csv(INPUT_FILE)

    print("===== BENCHMARK RESULTS =====")
    print(df.to_string(index=False))

    return df


def plot_frequent_itemsets(df):
    """Biểu đồ Minimum Support - Frequent Itemsets."""

    plt.figure(figsize=(8, 5))

    plt.plot(
        df["min_support"] * 100,
        df["frequent_itemsets"],
        marker="o"
    )

    plt.title(
        "Minimum Support vs Frequent Itemsets"
    )

    plt.xlabel("Minimum Support (%)")
    plt.ylabel("Number of Frequent Itemsets")

    plt.grid(True)

    plt.tight_layout()

    plt.savefig(
        f"{OUTPUT_DIR}/frequent_itemsets.png",
        dpi=300
    )

    plt.close()


def plot_association_rules(df):
    """Biểu đồ Minimum Support - Association Rules."""

    plt.figure(figsize=(8, 5))

    plt.plot(
        df["min_support"] * 100,
        df["association_rules"],
        marker="o"
    )

    plt.title(
        "Minimum Support vs Association Rules"
    )

    plt.xlabel("Minimum Support (%)")
    plt.ylabel("Number of Association Rules")

    plt.grid(True)

    plt.tight_layout()

    plt.savefig(
        f"{OUTPUT_DIR}/association_rules.png",
        dpi=300
    )

    plt.close()


def plot_execution_time(df):
    """Biểu đồ Minimum Support - Execution Time."""

    plt.figure(figsize=(8, 5))

    plt.plot(
        df["min_support"] * 100,
        df["total_time"],
        marker="o"
    )

    plt.title(
        "Minimum Support vs Execution Time"
    )

    plt.xlabel("Minimum Support (%)")
    plt.ylabel("Execution Time (seconds)")

    plt.grid(True)

    plt.tight_layout()

    plt.savefig(
        f"{OUTPUT_DIR}/execution_time.png",
        dpi=300
    )

    plt.close()


def main():

    # ==========================
    # 1. TẠO THƯ MỤC
    # ==========================

    os.makedirs(
        OUTPUT_DIR,
        exist_ok=True
    )

    # ==========================
    # 2. LOAD DATA
    # ==========================

    df = load_results()

    # ==========================
    # 3. VẼ BIỂU ĐỒ
    # ==========================

    print("\n===== CREATING PLOTS =====")

    plot_frequent_itemsets(df)

    print(
        "Created: "
        "frequent_itemsets.png"
    )

    plot_association_rules(df)

    print(
        "Created: "
        "association_rules.png"
    )

    plot_execution_time(df)

    print(
        "Created: "
        "execution_time.png"
    )

    print("\n===== DONE =====")

    print(
        f"Plots saved to: "
        f"{OUTPUT_DIR}"
    )


if __name__ == "__main__":
    main()