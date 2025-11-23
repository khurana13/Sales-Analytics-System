import pandas as pd

def load_and_clean_data(file_path):
    try:
        df = pd.read_csv(file_path)
    except FileNotFoundError:
        print(f"Error: File not found at {file_path}")
        return None
    df['Amount'] = pd.to_numeric(df['Amount'], errors='coerce')
    df['Profit'] = pd.to_numeric(df['Profit'], errors='coerce')
    df.dropna(subset=['Amount', 'Profit'], inplace=True)
    return df

def calculate_kpis(df):
    total_sales = df['Amount'].sum()
    total_profit = df['Profit'].sum()
    total_quantity = df['Quantity'].sum()
    average_profit_margin = (total_profit / total_sales) * 100 if total_sales else 0
    print("==============================================")
    print("      --- Key Performance Indicators (KPIs) ---     ")
    print("==============================================")
    print(f"Total Sales:            ${total_sales:,.2f}")
    print(f"Total Profit:           ${total_profit:,.2f}")
    print(f"Total Quantity Sold:    {int(total_quantity):,}")
    print(f"Average Profit Margin:  {average_profit_margin:.2f}%")
    print("==============================================")

def top_by(df, column, top_n=5, label="by Sales"):
    top_items = df.groupby(column)['Amount'].sum().sort_values(ascending=False).head(top_n)
    print(f"\n--- Top {top_n} {column}s {label} ---")
    for item, sales in top_items.items():
        print(f"{item:<20}: ${sales:,.2f}")
    print("==============================================")

def optimize_with_dp(df, budget_fraction=0.5):
    total_sales = df['Amount'].sum()
    category_summary = df.groupby('Category').agg({'Amount': 'sum', 'Profit': 'sum'}).reset_index()
    categories = category_summary['Category'].tolist()
    weights = category_summary['Amount'].astype(int).tolist()
    values = category_summary['Profit'].astype(int).tolist()
    budget = int(total_sales * budget_fraction)
    n = len(categories)
    dp = [[0] * (budget + 1) for _ in range(n + 1)]
    selected = [[False] * (budget + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        for w in range(budget + 1):
            if weights[i-1] <= w:
                if values[i-1] + dp[i-1][w - weights[i-1]] > dp[i-1][w]:
                    dp[i][w] = values[i-1] + dp[i-1][w - weights[i-1]]
                    selected[i][w] = True
                else:
                    dp[i][w] = dp[i-1][w]
            else:
                dp[i][w] = dp[i-1][w]
    selected_categories = []
    w = budget
    for i in range(n, 0, -1):
        if selected[i][w]:
            selected_categories.append(categories[i-1])
            w -= weights[i-1]
    max_profit_under_budget = dp[n][budget]
    print(f"\n--- Optimization: Max Profit under Budget (DP Knapsack) ---")
    print(f"Budget (as {budget_fraction*100:.0f}% of Total Sales): ${budget:,.2f}")
    print(f"Max Profit Achievable: ${max_profit_under_budget:,.2f}")
    print(f"Selected Categories: {', '.join(selected_categories)}")
    print("==============================================")

def optimize_with_greedy(df, budget_fraction=0.5):
    total_sales = df['Amount'].sum()
    category_summary = df.groupby('Category').agg({'Amount': 'sum', 'Profit': 'sum'}).reset_index()
    categories = category_summary['Category'].tolist()
    weights = category_summary['Amount'].tolist()
    values = category_summary['Profit'].tolist()
    budget = total_sales * budget_fraction
    items = [(values[i] / weights[i] if weights[i] > 0 else 0, categories[i], weights[i], values[i]) for i in range(len(categories))]
    items.sort(reverse=True, key=lambda x: x[0])
    total_profit = 0
    selected = []
    remaining_budget = budget
    for ratio, cat, wt, val in items:
        if remaining_budget >= wt:
            total_profit += val
            selected.append(cat)
            remaining_budget -= wt
        else:
            fraction = remaining_budget / wt
            total_profit += val * fraction
            selected.append(f"{cat} (fractional: {fraction:.2f})")
            break
    print(f"\n--- Optimization: Max Profit under Budget (Greedy Fractional Knapsack) ---")
    print(f"Budget (as {budget_fraction*100:.0f}% of Total Sales): ${budget:,.2f}")
    print(f"Max Profit Achievable: ${total_profit:,.2f}")
    print(f"Selected Categories: {', '.join(selected)}")
    print("==============================================")

def main():
    file_path = "Sales Dataset.csv"
    df = load_and_clean_data(file_path)
    if df is None:
        return
    while True:
        print("\n--- Sales Analytics Menu ---")
        print("1. Calculate KPIs")
        print("2. Top Categories by Sales")
        print("3. Top States by Sales")
        print("4. Find the best combination of categories to maximize profit without exceeding a budget")
        print("5. Find an approximate best combination of categories to maximize profit, allowing partial selections")
        print("6. Exit")
        choice = input("Choose an option (1-6): ").strip()
        if choice == '1':
            calculate_kpis(df)
        elif choice == '2':
            try:
                top_n = int(input("Enter number of top categories (default 5): ") or 5)
            except ValueError:
                print("Invalid input. Using default 5.")
                top_n = 5
            top_by(df, 'Category', top_n)
        elif choice == '3':
            try:
                top_n = int(input("Enter number of top states (default 5): ") or 5)
            except ValueError:
                print("Invalid input. Using default 5.")
                top_n = 5
            top_by(df, 'State', top_n)
        elif choice == '4':
            try:
                budget_input = input("Enter budget fraction (0-1, default 0.5): ").strip()
                budget_fraction = float(budget_input) if budget_input else 0.5
            except ValueError:
                print("Invalid input. Using default 0.5.")
                budget_fraction = 0.5
            optimize_with_dp(df, budget_fraction)
        elif choice == '5':
            try:
                budget_input = input("Enter budget fraction (0-1, default 0.5): ").strip()
                budget_fraction = float(budget_input) if budget_input else 0.5
            except ValueError:
                print("Invalid input. Using default 0.5.")
                budget_fraction = 0.5
            optimize_with_greedy(df, budget_fraction)
        elif choice == '6':
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
