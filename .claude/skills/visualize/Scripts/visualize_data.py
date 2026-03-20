"""
Data visualization and KPI analysis script.

Reads CSV files and generates KPIs and visualizations.
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
from datetime import datetime
import logging
import sys

# Setup paths
DATA_DIR = Path(r"c:\githunb\Claude\learnClaudeCode\.claude\skills\fetchAPI\data\2026-03-20_02-26-38")
OUTPUT_DIR = Path(r"c:\githunb\Claude\learnClaudeCode\.claude\skills\visualize\visualizations")
LOG_BASE_DIR = Path(r"c:\githunb\Claude\learnClaudeCode\.claude\skills\visualize\logs")

# Create output and log directories
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
LOG_BASE_DIR.mkdir(parents=True, exist_ok=True)

# Create log directory with timestamp
log_timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
log_dir = LOG_BASE_DIR / log_timestamp
log_dir.mkdir(parents=True, exist_ok=True)
log_file = log_dir / "visualize.log"

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(log_file),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)
plt.rcParams['font.size'] = 10

# Load data
logger.info("Loading data from: %s", DATA_DIR)
try:
    dim_customer = pd.read_csv(DATA_DIR / "dim_customer.csv")
    logger.info("Successfully loaded dim_customer.csv")
    dim_date = pd.read_csv(DATA_DIR / "dim_date.csv")
    logger.info("Successfully loaded dim_date.csv")
    dim_product = pd.read_csv(DATA_DIR / "dim_product.csv")
    logger.info("Successfully loaded dim_product.csv")
    dim_store = pd.read_csv(DATA_DIR / "dim_store.csv")
    logger.info("Successfully loaded dim_store.csv")
    fact_sales = pd.read_csv(DATA_DIR / "fact_sales.csv")
    logger.info("Successfully loaded fact_sales.csv")
    fact_returns = pd.read_csv(DATA_DIR / "fact_returns.csv")
    logger.info("Successfully loaded fact_returns.csv")

    logger.info("All data loaded successfully!")
    logger.info("Sales records: %d", len(fact_sales))
    logger.info("Returns records: %d", len(fact_returns))
except Exception as e:
    logger.error("Error loading data: %s", str(e), exc_info=True)
    sys.exit(1)

# Merge data for analysis
sales_data = fact_sales.merge(dim_date, left_on="date_sk", right_on="date_sk", how="left")
sales_data = sales_data.merge(dim_store, left_on="store_sk", right_on="store_sk", how="left")
sales_data = sales_data.merge(dim_product, left_on="product_sk", right_on="product_sk", how="left")
sales_data = sales_data.merge(dim_customer, left_on="customer_sk", right_on="customer_sk", how="left")

returns_data = fact_returns.merge(dim_date, left_on="date_sk", right_on="date_sk", how="left")
returns_data = returns_data.merge(dim_store, left_on="store_sk", right_on="store_sk", how="left")
returns_data = returns_data.merge(dim_product, left_on="product_sk", right_on="product_sk", how="left")
# Get customer info from sales table
customer_info = fact_sales[['sales_id', 'customer_sk']].merge(dim_customer, left_on="customer_sk", right_on="customer_sk", how="left")
returns_data = returns_data.merge(customer_info, on="sales_id", how="left")

# Build KPIs
logger.info("=== Building KPIs ===")
try:
    total_sales = fact_sales["net_amount"].sum()
    total_returns = fact_returns["refund_amount"].sum()
    net_sales = total_sales - total_returns
    avg_sales_per_store = fact_sales.groupby("store_sk")["net_amount"].mean().mean()
    avg_sales_per_product = fact_sales.groupby("product_sk")["net_amount"].mean().mean()
    avg_sales_per_customer = fact_sales.groupby("customer_sk")["net_amount"].mean().mean()

    logger.info("Total Sales: $%.2f", total_sales)
    logger.info("Total Returns: $%.2f", total_returns)
    logger.info("Net Sales: $%.2f", net_sales)
    logger.info("Average Sales per Store: $%.2f", avg_sales_per_store)
    logger.info("Average Sales per Product: $%.2f", avg_sales_per_product)
    logger.info("Average Sales per Customer: $%.2f", avg_sales_per_customer)
except Exception as e:
    logger.error("Error calculating KPIs: %s", str(e), exc_info=True)

# Visualization 1: Sales Trend Over Time
logger.info("Creating Sales Trend Over Time...")
sales_by_date = sales_data.groupby("date")["net_amount"].sum().reset_index()
sales_by_date = sales_by_date.sort_values("date")

plt.figure(figsize=(14, 6))
plt.plot(sales_by_date["date"], sales_by_date["net_amount"], linewidth=2, color="#1f77b4")
plt.title("Sales Trend Over Time", fontsize=14, fontweight="bold")
plt.xlabel("Date")
plt.ylabel("Sales Amount ($)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "sales_trend_over_time.png", dpi=300, bbox_inches="tight")
plt.close()

# Visualization 2: Sales by Store
logger.info("Creating Sales by Store...")
sales_by_store = sales_data.groupby("store_name")["net_amount"].sum().sort_values(ascending=False)

plt.figure(figsize=(12, 6))
sales_by_store.plot(kind="bar", color="#2ca02c")
plt.title("Total Sales by Store", fontsize=14, fontweight="bold")
plt.xlabel("Store")
plt.ylabel("Sales Amount ($)")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "sales_by_store.png", dpi=300, bbox_inches="tight")
plt.close()

# Visualization 3: Sales by Product
logger.info("Creating Sales by Product...")
sales_by_product = sales_data.groupby("product_name")["net_amount"].sum().sort_values(ascending=False).head(15)

plt.figure(figsize=(12, 6))
sales_by_product.plot(kind="barh", color="#d62728")
plt.title("Top 15 Sales by Product", fontsize=14, fontweight="bold")
plt.xlabel("Sales Amount ($)")
plt.ylabel("Product")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "sales_by_product.png", dpi=300, bbox_inches="tight")
plt.close()

# Visualization 4: Sales by Customer
logger.info("Creating Sales by Customer...")
sales_by_customer = sales_data.groupby("last_name")["net_amount"].sum().sort_values(ascending=False).head(15)

plt.figure(figsize=(12, 6))
sales_by_customer.plot(kind="barh", color="#ff7f0e")
plt.title("Top 15 Sales by Customer", fontsize=14, fontweight="bold")
plt.xlabel("Sales Amount ($)")
plt.ylabel("Customer")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "sales_by_customer.png", dpi=300, bbox_inches="tight")
plt.close()

# Visualization 5: Returns Trend Over Time
logger.info("Creating Returns Trend Over Time...")
returns_by_date = returns_data.groupby("date")["refund_amount"].sum().reset_index()
returns_by_date = returns_by_date.sort_values("date")

plt.figure(figsize=(14, 6))
plt.plot(returns_by_date["date"], returns_by_date["refund_amount"], linewidth=2, color="#d62728")
plt.title("Returns Trend Over Time", fontsize=14, fontweight="bold")
plt.xlabel("Date")
plt.ylabel("Return Amount ($)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "returns_trend_over_time.png", dpi=300, bbox_inches="tight")
plt.close()

# Visualization 6: Returns by Store
logger.info("Creating Returns by Store...")
returns_by_store = returns_data.groupby("store_name")["refund_amount"].sum().sort_values(ascending=False)

plt.figure(figsize=(12, 6))
returns_by_store.plot(kind="bar", color="#9467bd")
plt.title("Total Returns by Store", fontsize=14, fontweight="bold")
plt.xlabel("Store")
plt.ylabel("Return Amount ($)")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "returns_by_store.png", dpi=300, bbox_inches="tight")
plt.close()

# Visualization 7: Returns by Product
logger.info("Creating Returns by Product...")
returns_by_product = returns_data.groupby("product_name")["refund_amount"].sum().sort_values(ascending=False).head(15)

plt.figure(figsize=(12, 6))
returns_by_product.plot(kind="barh", color="#8c564b")
plt.title("Top 15 Returns by Product", fontsize=14, fontweight="bold")
plt.xlabel("Return Amount ($)")
plt.ylabel("Product")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "returns_by_product.png", dpi=300, bbox_inches="tight")
plt.close()

# Visualization 8: Returns by Customer
logger.info("Creating Returns by Customer...")
returns_data['customer_name'] = returns_data['last_name']
returns_by_customer = returns_data.groupby("customer_name")["refund_amount"].sum().sort_values(ascending=False).head(15)

plt.figure(figsize=(12, 6))
returns_by_customer.plot(kind="barh", color="#e377c2")
plt.title("Top 15 Returns by Customer", fontsize=14, fontweight="bold")
plt.xlabel("Return Amount ($)")
plt.ylabel("Customer")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "returns_by_customer.png", dpi=300, bbox_inches="tight")
plt.close()

logger.info("[OK] All visualizations saved to %s", OUTPUT_DIR)
logger.info("[OK] Visualization complete!")
