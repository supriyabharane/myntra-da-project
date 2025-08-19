def load_data(file_path):
    import pandas as pd
    """Load sales data from a CSV file."""
    try:
        data = pd.read_csv(file_path)
        return data
    except Exception as e:
        print(f"Error loading data: {e}")
        return None

def clean_data(data):
    """Clean the sales data by handling missing values and duplicates."""
    if data is not None:
        # Drop duplicates
        data = data.drop_duplicates()
        # Fill missing values with appropriate methods
        data.fillna(method='ffill', inplace=True)
        return data
    return None

def visualize_sales(data):
    import matplotlib.pyplot as plt
    """Visualize sales data by category."""
    if data is not None:
        sales_by_category = data.groupby('category')['sales_amount'].sum().sort_values()
        sales_by_category.plot(kind='barh', color='skyblue')
        plt.title('Sales by Category')
        plt.xlabel('Sales Amount')
        plt.ylabel('Category')
        plt.show()

def generate_summary(data):
    """Generate a summary report of the sales data."""
    if data is not None:
        summary = {
            'total_sales': data['sales_amount'].sum(),
            'total_products_sold': data['product_id'].nunique(),
            'total_transactions': data.shape[0]
        }
        return summary
    return None