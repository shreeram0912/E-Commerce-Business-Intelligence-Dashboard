"""
Data Processor Module for E-Commerce Dashboard
Handles data loading, cleaning, validation, and KPI calculations
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import warnings

warnings.filterwarnings('ignore')


class ECommerceDataProcessor:
    """Main data processing class for e-commerce analytics"""
    
    def __init__(self):
        self.df = None
        self.original_df = None
        self.kpis = {}
        self.category_stats = None
        self.product_stats = None
        self.daily_sales = None
        self.monthly_sales = None
        self.regional_stats = None
        self.customer_stats = None
        
    def generate_sample_data(self):
        """Generate realistic sample e-commerce dataset"""
        np.random.seed(42)
        
        # Date range for 2+ years
        start_date = datetime(2022, 1, 1)
        end_date = datetime(2024, 12, 31)
        date_range = pd.date_range(start=start_date, end=end_date, freq='D')
        
        # Generate transactions
        n_transactions = 100000
        
        categories = ['Electronics', 'Fashion', 'Home & Garden', 'Sports', 
                     'Beauty', 'Books', 'Toys', 'Food & Beverages']
        products = [f'Product_{i}' for i in range(1, 501)]
        regions = ['North', 'South', 'East', 'West', 'Central']
        
        data = {
            'transaction_id': range(1, n_transactions + 1),
            'date': np.random.choice(date_range, n_transactions),
            'customer_id': np.random.randint(1, 10000, n_transactions),
            'category': np.random.choice(categories, n_transactions, p=[0.20, 0.18, 0.15, 0.12, 0.10, 0.08, 0.10, 0.07]),
            'product_name': np.random.choice(products, n_transactions),
            'quantity': np.random.randint(1, 10, n_transactions),
            'unit_price': np.random.uniform(10, 500, n_transactions),
            'discount_percent': np.random.choice([0, 5, 10, 15, 20, 25], n_transactions, p=[0.5, 0.15, 0.15, 0.10, 0.07, 0.03]),
            'region': np.random.choice(regions, n_transactions),
            'payment_method': np.random.choice(['Credit Card', 'Debit Card', 'PayPal', 'Wallet'], n_transactions),
            'shipping_days': np.random.randint(1, 15, n_transactions),
            'customer_rating': np.random.uniform(1, 5, n_transactions),
        }
        
        self.df = pd.DataFrame(data)
        self.original_df = self.df.copy()
        
        # Calculate derived columns
        self.df['discount_amount'] = self.df['unit_price'] * self.df['quantity'] * (self.df['discount_percent'] / 100)
        self.df['total_amount'] = (self.df['unit_price'] * self.df['quantity']) - self.df['discount_amount']
        self.df['date'] = pd.to_datetime(self.df['date'])
        self.df['month'] = self.df['date'].dt.to_period('M')
        self.df['week'] = self.df['date'].dt.to_period('W')
        self.df['day_of_week'] = self.df['date'].dt.day_name()
        
        return self.df
    
    def clean_data(self):
        """Clean and validate data"""
        if self.df is None:
            raise ValueError("No data loaded")
        
        initial_rows = len(self.df)
        
        # Remove duplicates
        self.df = self.df.drop_duplicates()
        
        # Handle missing values
        self.df = self.df.dropna()
        
        # Remove invalid transactions
        self.df = self.df[self.df['total_amount'] > 0]
        self.df = self.df[self.df['quantity'] > 0]
        self.df = self.df[self.df['unit_price'] > 0]
        self.df = self.df[self.df['customer_rating'] >= 1]
        self.df = self.df[self.df['customer_rating'] <= 5]
        
        # Ensure correct data types
        self.df['transaction_id'] = self.df['transaction_id'].astype(int)
        self.df['customer_id'] = self.df['customer_id'].astype(int)
        self.df['quantity'] = self.df['quantity'].astype(int)
        self.df['shipping_days'] = self.df['shipping_days'].astype(int)
        
        rows_removed = initial_rows - len(self.df)
        return {
            'initial_rows': initial_rows,
            'final_rows': len(self.df),
            'rows_removed': rows_removed,
            'data_quality': ((len(self.df) / initial_rows) * 100) if initial_rows > 0 else 0
        }
    
    def validate_data(self):
        """Validate data quality"""
        validation = {
            'total_records': len(self.df),
            'date_range': f"{self.df['date'].min().date()} to {self.df['date'].max().date()}",
            'missing_values': self.df.isnull().sum().sum(),
            'duplicate_rows': self.df.duplicated().sum(),
            'negative_values': (self.df['total_amount'] < 0).sum(),
            'zero_quantity': (self.df['quantity'] == 0).sum(),
            'unique_customers': self.df['customer_id'].nunique(),
            'unique_products': self.df['product_name'].nunique(),
            'unique_categories': self.df['category'].nunique(),
        }
        return validation
    
    def calculate_kpis(self):
        """Calculate key performance indicators"""
        if self.df is None:
            raise ValueError("No cleaned data available")
        
        # Revenue metrics
        self.kpis['total_revenue'] = self.df['total_amount'].sum()
        self.kpis['total_discount'] = self.df['discount_amount'].sum()
        self.kpis['gross_revenue'] = self.kpis['total_revenue'] + self.kpis['total_discount']
        
        # Order metrics
        self.kpis['total_orders'] = len(self.df)
        self.kpis['total_items_sold'] = self.df['quantity'].sum()
        
        # Customer metrics
        self.kpis['unique_customers'] = self.df['customer_id'].nunique()
        self.kpis['avg_order_value'] = self.kpis['total_revenue'] / self.kpis['total_orders']
        self.kpis['avg_items_per_order'] = self.kpis['total_items_sold'] / self.kpis['total_orders']
        self.kpis['orders_per_customer'] = self.kpis['total_orders'] / self.kpis['unique_customers']
        
        # Discount metrics
        self.kpis['discount_rate'] = (self.kpis['total_discount'] / self.kpis['gross_revenue']) * 100
        
        # Quality metrics
        self.kpis['avg_rating'] = self.df['customer_rating'].mean()
        self.kpis['avg_shipping_days'] = self.df['shipping_days'].mean()
        
        return self.kpis
    
    def get_category_analysis(self):
        """Get category-wise performance"""
        analysis = self.df.groupby('category').agg({
            'total_amount': ['sum', 'mean', 'count'],
            'quantity': 'sum',
            'discount_amount': 'sum',
            'customer_id': 'nunique',
            'customer_rating': 'mean'
        }).round(2)
        
        analysis.columns = ['Revenue', 'Avg_Order_Value', 'Orders', 'Units_Sold', 
                           'Total_Discount', 'Unique_Customers', 'Avg_Rating']
        analysis = analysis.reset_index()
        analysis['Profit_Margin'] = ((analysis['Revenue'] - analysis['Total_Discount']) / 
                                    analysis['Revenue'] * 100).round(2)
        
        self.category_stats = analysis.sort_values('Revenue', ascending=False)
        return self.category_stats
    
    def get_product_analysis(self):
        """Get product-wise performance"""
        analysis = self.df.groupby('product_name').agg({
            'total_amount': ['sum', 'count', 'mean'],
            'quantity': 'sum',
            'category': 'first',
            'discount_percent': 'mean',
            'customer_rating': 'mean'
        }).round(2)
        
        analysis.columns = ['Revenue', 'Orders', 'Avg_Order_Value', 'Units_Sold', 
                           'Category', 'Avg_Discount', 'Avg_Rating']
        analysis = analysis.reset_index()
        
        self.product_stats = analysis.sort_values('Revenue', ascending=False).head(30)
        return self.product_stats
    
    def get_daily_sales(self):
        """Get daily sales metrics"""
        daily = self.df.groupby(self.df['date'].dt.date).agg({
            'total_amount': 'sum',
            'transaction_id': 'count',
            'quantity': 'sum',
            'customer_id': 'nunique'
        }).reset_index()
        
        daily.columns = ['Date', 'Revenue', 'Orders', 'Units', 'Customers']
        daily['Date'] = pd.to_datetime(daily['Date'])
        
        self.daily_sales = daily.sort_values('Date')
        return self.daily_sales
    
    def get_monthly_sales(self):
        """Get monthly sales metrics"""
        monthly = self.df.copy()
        monthly['YearMonth'] = monthly['date'].dt.to_period('M')
        
        monthly_agg = monthly.groupby('YearMonth').agg({
            'total_amount': 'sum',
            'transaction_id': 'count',
            'quantity': 'sum',
            'discount_amount': 'sum',
            'customer_id': 'nunique',
            'customer_rating': 'mean'
        }).reset_index()
        
        monthly_agg.columns = ['YearMonth', 'Revenue', 'Orders', 'Units', 'Discounts', 'Customers', 'Avg_Rating']
        monthly_agg['YearMonth'] = monthly_agg['YearMonth'].astype(str)
        
        self.monthly_sales = monthly_agg.sort_values('YearMonth')
        return self.monthly_sales
    
    def get_regional_analysis(self):
        """Get region-wise performance"""
        analysis = self.df.groupby('region').agg({
            'total_amount': ['sum', 'mean', 'count'],
            'quantity': 'sum',
            'customer_id': 'nunique',
            'customer_rating': 'mean'
        }).round(2)
        
        analysis.columns = ['Revenue', 'Avg_Order_Value', 'Orders', 'Units', 'Customers', 'Avg_Rating']
        analysis = analysis.reset_index()
        
        self.regional_stats = analysis.sort_values('Revenue', ascending=False)
        return self.regional_stats
    
    def get_top_customers(self, n=15):
        """Get top customers by revenue"""
        top_cust = self.df.groupby('customer_id').agg({
            'total_amount': 'sum',
            'transaction_id': 'count',
            'customer_rating': 'mean'
        }).reset_index()
        
        top_cust.columns = ['Customer_ID', 'Total_Revenue', 'Orders', 'Avg_Rating']
        top_cust = top_cust.sort_values('Total_Revenue', ascending=False).head(n)
        
        self.customer_stats = top_cust
        return top_cust
    
    def get_payment_analysis(self):
        """Get payment method analysis"""
        payment = self.df.groupby('payment_method').agg({
            'total_amount': 'sum',
            'transaction_id': 'count'
        }).reset_index()
        
        payment.columns = ['Payment_Method', 'Revenue', 'Orders']
        return payment.sort_values('Revenue', ascending=False)
    
    def get_time_series_data(self):
        """Get time series data for trends"""
        ts_data = self.df.groupby(self.df['date'].dt.date).agg({
            'total_amount': 'sum',
            'transaction_id': 'count'
        }).reset_index()
        
        ts_data.columns = ['Date', 'Revenue', 'Orders']
        ts_data['Date'] = pd.to_datetime(ts_data['Date'])
        
        return ts_data.sort_values('Date')
    
    def process_all(self):
        """Run complete processing pipeline"""
        self.generate_sample_data()
        self.clean_data()
        self.calculate_kpis()
        self.get_category_analysis()
        self.get_product_analysis()
        self.get_daily_sales()
        self.get_monthly_sales()
        self.get_regional_analysis()
        self.get_top_customers()
        
        return self.df


if __name__ == "__main__":
    processor = ECommerceDataProcessor()
    processor.process_all()
    print("Data processing completed!")
