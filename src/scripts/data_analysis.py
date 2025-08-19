import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from utils.helpers import load_data, clean_data, generate_summary

def main():
    # Load the sales data
    sales_data = load_data('data/myntra_sales_data.csv')
    
    # Clean the data
    cleaned_data = clean_data(sales_data)
    
    # Generate summary statistics
    summary = generate_summary(cleaned_data)
    
    # Print summary statistics
    print("Summary Statistics:")
    print(summary)
    
    # Visualize sales trends
    plt.figure(figsize=(10, 6))
    cleaned_data['date_of_sale'] = pd.to_datetime(cleaned_data['date_of_sale'])
    sales_trends = cleaned_data.groupby(cleaned_data['date_of_sale'].dt.to_period('M')).sum()
    sales_trends['sales_amount'].plot(kind='line', marker='o')
    plt.title('Monthly Sales Trends')
    plt.xlabel('Month')
    plt.ylabel('Sales Amount')
    plt.grid()
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    main()