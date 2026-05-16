"""Sales analysis: top customers, category summary, monthly trend charts."""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

INPUT_PATH = Path(__file__).parent / "archive (1)" / "sales_data.csv"
OUTPUT_DIR = Path(__file__).parent / "charts"

QUALITY_UNIT_PRICE = {
    "Economy": 25,
    "Standard": 50,
    "Premium": 85,
    "New": 65,
    "Refurbished": 35,
    "Grade A": 55,
    "Open Box": 40,
    "Grade B": 30,
}

PRODUCT_CATEGORY = {
    "Air Purifier HEPA": "Home & Kitchen",
    "Baby Monitor HD": "Electronics",
    "Backpack Travel 40L": "Sports & Outdoors",
    "Bamboo Cutting Board": "Home & Kitchen",
    "Bluetooth Speaker Mini": "Electronics",
    "Board Game Strategy": "Toys & Games",
    "Camping Tent 2-Person": "Sports & Outdoors",
    "Cast Iron Skillet": "Home & Kitchen",
    "Ceramic Coffee Mug Set": "Home & Kitchen",
    "Cookware Non-Stick Set": "Home & Kitchen",
    "Desk Organizer Wood": "Office",
    "Electric Kettle 1.7L": "Home & Kitchen",
    "Electric Toothbrush": "Health & Beauty",
    "Essential Oil Diffuser": "Home & Kitchen",
    "Face Moisturizer SPF": "Health & Beauty",
    "Fitness Resistance Bands": "Sports & Outdoors",
    "Gaming Keyboard RGB": "Electronics",
    "Garden Hose 50ft": "Home & Garden",
    "Hair Dryer Ionic": "Health & Beauty",
    "Hiking Boots Waterproof": "Sports & Outdoors",
    "Insulated Lunch Box": "Home & Kitchen",
    "Kitchen Knife Set": "Home & Kitchen",
    "LED Desk Lamp": "Electronics",
    "Laptop Stand Adjustable": "Office",
    "Mechanical Pencil Set": "Office",
    "Memory Foam Pillow": "Home & Bedding",
    "Noise Cancelling Earbuds": "Electronics",
    "Office Chair Cushion": "Office",
    "Organic Cotton T-Shirt": "Fashion",
    "Pet Food Premium 5kg": "Pets",
    "Plant Pot Ceramic": "Home & Garden",
    "Portable Phone Charger": "Electronics",
    "Protein Powder Vanilla": "Health & Beauty",
    "Reusable Grocery Bags": "Home & Kitchen",
    "Running Shoes Pro": "Sports & Outdoors",
    "Scented Candle Gift Set": "Home & Garden",
    "Silk Pillowcase": "Home & Bedding",
    "Smart Watch Band": "Electronics",
    "Stainless Steel Water Bottle": "Sports & Outdoors",
    "Sunglasses Polarized": "Fashion",
    "Sunscreen SPF 50": "Health & Beauty",
    "Tablet Stand Foldable": "Office",
    "Tea Sampler Box": "Food & Beverage",
    "Vitamin D3 Supplements": "Health & Beauty",
    "Wall Clock Modern": "Home & Kitchen",
    "Wine Glass Set Crystal": "Home & Kitchen",
    "Winter Jacket Down": "Fashion",
    "Wireless Bluetooth Headphones": "Electronics",
    "Wireless Mouse Ergonomic": "Electronics",
    "Yoga Mat Premium": "Sports & Outdoors",
}


def load_and_prepare(path: Path) -> pd.DataFrame:
    df = pd.read_csv(path)
    df = df.drop_duplicates(subset=["order_id"], keep="first")
    date_str = df["order_id"].str.extract(r"ORD-(\d{8})-", expand=False)
    df["order_date"] = pd.to_datetime(date_str, format="%Y%m%d", errors="coerce")
    df = df.dropna(subset=["order_date"])
    df["quality"] = df["quality"].str.strip().str.title()
    df["category"] = df["order_name"].map(PRODUCT_CATEGORY).fillna("Other")
    df["sales_amount"] = df["quality"].map(QUALITY_UNIT_PRICE).fillna(50)
    df["order_month"] = df["order_date"].dt.to_period("M").astype(str)
    return df


def top_customers_by_orders(df: pd.DataFrame, n: int = 5) -> pd.DataFrame:
    summary = (
        df.groupby("customer_name", as_index=False)
        .agg(orders=("order_id", "count"), total_sales=("sales_amount", "sum"))
        .sort_values("orders", ascending=False)
        .head(n)
    )
    return summary


def category_sales_summary(df: pd.DataFrame) -> pd.DataFrame:
    return (
        df.groupby("category", as_index=False)
        .agg(orders=("order_id", "count"), total_sales=("sales_amount", "sum"))
        .sort_values("total_sales", ascending=False)
    )


def monthly_order_trend(df: pd.DataFrame) -> pd.DataFrame:
    return (
        df.groupby("order_month", as_index=False)
        .agg(orders=("order_id", "count"), total_sales=("sales_amount", "sum"))
        .sort_values("order_month")
    )


def plot_top_customers(summary: pd.DataFrame, out_path: Path) -> None:
    fig, ax = plt.subplots(figsize=(10, 6))
    bars = ax.barh(summary["customer_name"], summary["orders"], color="#2563eb")
    ax.set_xlabel("Number of Orders")
    ax.set_title("Top 5 Customers by Order Count")
    ax.invert_yaxis()
    for bar, sales in zip(bars, summary["total_sales"]):
        ax.text(
            bar.get_width() + 0.3,
            bar.get_y() + bar.get_height() / 2,
            f"${sales:,.0f}",
            va="center",
            fontsize=9,
            color="#374151",
        )
    fig.tight_layout()
    fig.savefig(out_path, dpi=150, bbox_inches="tight")
    plt.close(fig)


def plot_category_sales(summary: pd.DataFrame, out_path: Path) -> None:
    fig, ax1 = plt.subplots(figsize=(12, 6))
    x = range(len(summary))
    ax1.bar(x, summary["total_sales"], color="#059669", label="Sales ($)")
    ax1.set_ylabel("Estimated Sales ($)", color="#059669")
    ax1.set_xticks(x)
    ax1.set_xticklabels(summary["category"], rotation=35, ha="right")
    ax1.set_title("Category-Wise Sales Summary")

    ax2 = ax1.twinx()
    ax2.plot(x, summary["orders"], color="#dc2626", marker="o", linewidth=2, label="Orders")
    ax2.set_ylabel("Order Count", color="#dc2626")

    lines1, labels1 = ax1.get_legend_handles_labels()
    lines2, labels2 = ax2.get_legend_handles_labels()
    ax1.legend(lines1 + lines2, labels1 + labels2, loc="upper right")

    fig.tight_layout()
    fig.savefig(out_path, dpi=150, bbox_inches="tight")
    plt.close(fig)


def plot_monthly_trend(trend: pd.DataFrame, out_path: Path) -> None:
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.plot(trend["order_month"], trend["orders"], marker="o", linewidth=2, color="#7c3aed")
    ax.fill_between(range(len(trend)), trend["orders"], alpha=0.15, color="#7c3aed")
    ax.set_xlabel("Month")
    ax.set_ylabel("Orders")
    ax.set_title("Monthly Order Trend (2024)")
    plt.xticks(rotation=45, ha="right")
    ax.grid(axis="y", linestyle="--", alpha=0.4)
    fig.tight_layout()
    fig.savefig(out_path, dpi=150, bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    OUTPUT_DIR.mkdir(exist_ok=True)
    df = load_and_prepare(INPUT_PATH)

    top5 = top_customers_by_orders(df)
    category_summary = category_sales_summary(df)
    monthly = monthly_order_trend(df)

    top5.to_csv(OUTPUT_DIR / "top_5_customers.csv", index=False)
    category_summary.to_csv(OUTPUT_DIR / "category_sales_summary.csv", index=False)
    monthly.to_csv(OUTPUT_DIR / "monthly_order_trend.csv", index=False)

    plot_top_customers(top5, OUTPUT_DIR / "top_5_customers.png")
    plot_category_sales(category_summary, OUTPUT_DIR / "category_wise_sales.png")
    plot_monthly_trend(monthly, OUTPUT_DIR / "monthly_order_trend.png")

    print("=== Top 5 Customers by Orders ===")
    print(top5.to_string(index=False))
    print("\n=== Category-Wise Sales Summary ===")
    print(category_summary.to_string(index=False))
    print("\n=== Monthly Order Trend ===")
    print(monthly.to_string(index=False))
    print(f"\nCharts saved to: {OUTPUT_DIR.resolve()}")


if __name__ == "__main__":
    main()
