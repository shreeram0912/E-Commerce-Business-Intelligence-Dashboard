"""
E-Commerce Business Intelligence Dashboard
Production-ready Streamlit application for data analytics and visualization
"""

import streamlit as st
import pandas as pd
import numpy as np
from data_processor import ECommerceDataProcessor
from visualizations import StreamlitVisualizations
import plotly.graph_objects as go
from datetime import datetime, timedelta

# Set page configuration
st.set_page_config(
    page_title="E-Commerce BI Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        'About': "# E-Commerce Business Intelligence Dashboard\nProduction-ready analytics platform"
    }
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main {
        padding-top: 1rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1.5rem;
        border-radius: 0.5rem;
        border-left: 4px solid #1f77b4;
    }
    .header-container {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 0.5rem;
        color: white;
        margin-bottom: 2rem;
    }
    </style>
""", unsafe_allow_html=True)


@st.cache_resource
def load_and_process_data():
    """Load and process data with caching"""
    processor = ECommerceDataProcessor()
    processor.process_all()
    return processor


@st.cache_data
def get_filtered_data(df, category, region):
    """Filter data based on selections"""
    filtered_df = df.copy()
    
    if category != "All Categories":
        filtered_df = filtered_df[
            filtered_df['category'] == category
        ]
    
    if region != "All Regions":
        filtered_df = filtered_df[
            filtered_df['region'] == region
        ]
    
    return filtered_df


def format_currency(value):
    """Format value as currency"""
    return f"${value:,.0f}"


def format_number(value):
    """Format large numbers"""
    return f"{value:,}"


def main():
    # Header
    st.markdown("""
    <div class="header-container">
        <h1>📊 E-Commerce Business Intelligence Dashboard</h1>
        <p>Real-time analytics and insights for data-driven decision making</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Load data
    with st.spinner("Loading data..."):
        processor = load_and_process_data()
    
    # Sidebar - Filters
    st.sidebar.title("🔍 Dashboard Filters")
    st.sidebar.markdown("---")
    
    # Get unique values for filters
    categories = ["All Categories"] + sorted(processor.df['category'].unique().tolist())
    regions = ["All Regions"] + sorted(processor.df['region'].unique().tolist())
    
    selected_category = st.sidebar.selectbox("Select Category:", categories, key="category_filter")
    selected_region = st.sidebar.selectbox("Select Region:", regions, key="region_filter")
    
    st.sidebar.markdown("---")
    
    # Apply filters
    filtered_df = get_filtered_data(
        processor.df,
        selected_category,
        selected_region
    )
    
    # Calculate metrics for filtered data
    total_revenue = filtered_df['total_amount'].sum()
    total_orders = len(filtered_df)
    total_customers = filtered_df['customer_id'].nunique()
    avg_order_value = total_revenue / total_orders if total_orders > 0 else 0
    total_items = filtered_df['quantity'].sum()
    avg_rating = filtered_df['customer_rating'].mean()
    
    # Display KPI Metrics
    st.markdown("### 📈 Key Performance Indicators")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            label="Total Revenue",
            value=format_currency(total_revenue),
            delta=f"+{total_orders} orders",
            delta_color="off"
        )
    
    with col2:
        st.metric(
            label="Total Orders",
            value=format_number(total_orders),
            delta=f"Avg: {format_currency(avg_order_value)}",
            delta_color="off"
        )
    
    with col3:
        st.metric(
            label="Unique Customers",
            value=format_number(total_customers),
            delta=f"Orders/Customer: {(total_orders/total_customers):.2f}" if total_customers > 0 else "N/A",
            delta_color="off"
        )
    
    with col4:
        st.metric(
            label="Avg Rating",
            value=f"{avg_rating:.2f}/5.0",
            delta=f"Items Sold: {format_number(total_items)}",
            delta_color="off"
        )
    
    st.markdown("---")
    
    # Create visualizations
    viz = StreamlitVisualizations()
    
    # Recalculate statistics for filtered data
    filtered_daily = filtered_df.groupby(filtered_df['date'].dt.date).agg({
        'total_amount': 'sum',
        'transaction_id': 'count',
        'quantity': 'sum',
        'customer_id': 'nunique'
    }).reset_index()
    filtered_daily.columns = ['Date', 'Revenue', 'Orders', 'Units', 'Customers']
    filtered_daily['Date'] = pd.to_datetime(filtered_daily['Date'])
    
    filtered_monthly = filtered_df.copy()
    filtered_monthly['YearMonth'] = filtered_monthly['date'].dt.to_period('M')
    filtered_monthly_agg = filtered_monthly.groupby('YearMonth').agg({
        'total_amount': 'sum',
        'transaction_id': 'count',
        'quantity': 'sum',
        'discount_amount': 'sum',
        'customer_id': 'nunique',
        'customer_rating': 'mean'
    }).reset_index()
    filtered_monthly_agg.columns = ['YearMonth', 'Revenue', 'Orders', 'Units', 'Discounts', 'Customers', 'Avg_Rating']
    filtered_monthly_agg['YearMonth'] = filtered_monthly_agg['YearMonth'].astype(str)
    
    filtered_category = filtered_df.groupby('category').agg({
        'total_amount': ['sum', 'mean', 'count'],
        'quantity': 'sum',
        'discount_amount': 'sum',
        'customer_id': 'nunique',
        'customer_rating': 'mean'
    }).round(2)
    filtered_category.columns = ['Revenue', 'Avg_Order_Value', 'Orders', 'Units_Sold', 'Discounts', 'Unique_Customers', 'Avg_Rating']
    filtered_category = filtered_category.reset_index()
    filtered_category['Profit_Margin'] = ((filtered_category['Revenue'] - filtered_category['Discounts']) / 
                                         filtered_category['Revenue'] * 100).round(2)
    filtered_category = filtered_category.sort_values('Revenue', ascending=False)
    
    filtered_products = filtered_df.groupby('product_name').agg({
        'total_amount': ['sum', 'count', 'mean'],
        'quantity': 'sum',
        'category': 'first',
        'discount_percent': 'mean',
        'customer_rating': 'mean'
    }).round(2)
    filtered_products.columns = ['Revenue', 'Orders', 'Avg_Order_Value', 'Units_Sold', 'category', 'Avg_Discount', 'Avg_Rating']
    filtered_products = filtered_products.reset_index()
    filtered_products = filtered_products.sort_values('Revenue', ascending=False).head(30)
    
    filtered_region = filtered_df.groupby('region').agg({
        'total_amount': ['sum', 'mean', 'count'],
        'quantity': 'sum',
        'customer_id': 'nunique',
        'customer_rating': 'mean'
    }).round(2)
    filtered_region.columns = ['Revenue', 'Avg_Order_Value', 'Orders', 'Units', 'Customers', 'Avg_Rating']
    filtered_region = filtered_region.reset_index()
    filtered_region = filtered_region.sort_values('Revenue', ascending=False)
    
    filtered_customers = filtered_df.groupby('customer_id').agg({
        'total_amount': 'sum',
        'transaction_id': 'count',
        'customer_rating': 'mean'
    }).reset_index()
    filtered_customers.columns = ['Customer_ID', 'Total_Revenue', 'Orders', 'Avg_Rating']
    filtered_customers = filtered_customers.sort_values('Total_Revenue', ascending=False).head(15)
    
    filtered_payment = filtered_df.groupby('payment_method').agg({
        'total_amount': 'sum',
        'transaction_id': 'count'
    }).reset_index()
    filtered_payment.columns = ['Payment_Method', 'Revenue', 'Orders']
    filtered_payment = filtered_payment.sort_values('Revenue', ascending=False)
    
    # Row 1: Revenue trends
    st.markdown("### 📊 Revenue Analysis")
    col1, col2 = st.columns(2)
    
    with col1:
        fig_trend = viz.revenue_trend(filtered_daily)
        st.plotly_chart(fig_trend, width="stretch")
    
    with col2:
        fig_monthly = viz.monthly_revenue(filtered_monthly_agg)
        st.plotly_chart(fig_monthly, width="stretch")
    
    # Row 2: Category and Product Performance
    st.markdown("### 🏆 Category & Product Performance")
    col1, col2 = st.columns(2)
    
    with col1:
        fig_category = viz.category_revenue(filtered_category)
        st.plotly_chart(fig_category, width="stretch")
    
    with col2:
        fig_products = viz.top_products(filtered_products)
        st.plotly_chart(fig_products, width="stretch")
    
    # Row 3: Distribution Analysis
    st.markdown("### 🗺️ Distribution Analysis")
    col1, col2 = st.columns(2)
    
    with col1:
        fig_region = viz.region_distribution(filtered_region)
        st.plotly_chart(fig_region, width="stretch")
    
    with col2:
        fig_orders_cat = viz.orders_by_category(filtered_category)
        st.plotly_chart(fig_orders_cat, width="stretch")
    
    # Row 4: Comparison Charts
    st.markdown("### 📈 Performance Comparisons")
    col1, col2 = st.columns(2)
    
    with col1:
        fig_rev_orders = viz.revenue_vs_orders(filtered_daily)
        st.plotly_chart(fig_rev_orders, width="stretch")
    
    with col2:
        fig_discount = viz.discount_impact(filtered_monthly_agg)
        st.plotly_chart(fig_discount, width="stretch")
    
    # Row 5: Customer and Payment Analysis
    st.markdown("### 👥 Customer & Payment Analysis")
    col1, col2 = st.columns(2)
    
    with col1:
        fig_customers = viz.top_customers_chart(filtered_customers)
        st.plotly_chart(fig_customers, width="stretch")
    
    with col2:
        fig_payment = viz.payment_method_distribution(filtered_payment)
        st.plotly_chart(fig_payment, width="stretch")
    
    # Row 6: Additional Insights
    st.markdown("### 📊 Additional Insights")
    col1, col2 = st.columns(2)
    
    with col1:
        fig_aov = viz.category_metrics_box(filtered_category)
        st.plotly_chart(fig_aov, width="stretch")
    
    with col2:
        fig_rating = viz.rating_distribution(filtered_df)
        st.plotly_chart(fig_rating, width="stretch")
    
    # Data Tables Section
    st.markdown("### 📋 Data Tables")
    
    tab1, tab2, tab3, tab4 = st.tabs(["Category Metrics", "Top Products", "Top Customers", "Regional Metrics"])
    
    with tab1:
        st.dataframe(
            filtered_category[['category', 'Revenue', 'Orders', 'Units_Sold', 'Avg_Order_Value', 'Profit_Margin', 'Avg_Rating']],
            width="stretch",
            hide_index=True
        )
    
    with tab2:
        st.dataframe(
            filtered_products[['product_name', 'category', 'Revenue', 'Orders', 'Units_Sold', 'Avg_Order_Value', 'Avg_Rating']],
            width="stretch",
            hide_index=True
        )
    
    with tab3:
        st.dataframe(
            filtered_customers[['Customer_ID', 'Total_Revenue', 'Orders', 'Avg_Rating']],
            width="stretch",
            hide_index=True
        )
    
    with tab4:
        st.dataframe(
            filtered_region[['region', 'Revenue', 'Orders', 'Units', 'Customers', 'Avg_Rating']],
            width="stretch",
            hide_index=True
        )
    
    # Sidebar - Additional Info
    st.sidebar.markdown("---")
    st.sidebar.markdown("### ℹ️ Dashboard Information")
    st.sidebar.info(
        "**E-Commerce BI Dashboard**\n\n"
        "This dashboard provides comprehensive analytics for e-commerce operations including:\n\n"
        "✅ Revenue & Sales Analysis\n"
        "✅ Product Performance\n"
        "✅ Customer Insights\n"
        "✅ Regional Distribution\n"
        "✅ Payment Methods\n"
        "✅ Rating & Feedback\n\n"
        "Use filters to explore specific categories and regions."
    )
    
    # Footer
    st.markdown("---")
    st.markdown(
        """
        <div style='text-align: center; color: #7f8c8d; font-size: 0.9em;'>
            <p>E-Commerce Business Intelligence Dashboard | Built with Streamlit & Plotly</p>
            <p>Data updated: {}</p>
        </div>
        """.format(datetime.now().strftime("%Y-%m-%d %H:%M:%S")),
        unsafe_allow_html=True
    )


if __name__ == "__main__":
    main()
