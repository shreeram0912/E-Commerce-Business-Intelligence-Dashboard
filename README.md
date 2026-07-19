# 📊 E-Commerce Business Intelligence Dashboard

A **production-ready** Business Intelligence dashboard for e-commerce data analysis using **Streamlit** and **Plotly**. This comprehensive analytics platform transforms raw e-commerce data into meaningful business insights.

![Dashboard](https://img.shields.io/badge/Status-Production%20Ready-brightgreen)
![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Plotly](https://img.shields.io/badge/Plotly-Charts-3F4F75)
![Streamlit Cloud](https://img.shields.io/badge/Streamlit%20Cloud-Deployment-FF4B4B)
![Streamlit](https://img.shields.io/badge/Streamlit-red)
![Pandas](https://img.shields.io/badge/Pandas-150458)
![NumPy](https://img.shields.io/badge/NumPy-013243)
![Visual Studio Code](https://img.shields.io/badge/Visual%20Studio%20Code-007ACC)
![GitHub](https://img.shields.io/badge/GitHub-181717)

## 🎯 Features

### ✨ Core Capabilities
- **Real-time Data Processing**: Efficient cleaning, validation, and KPI calculation
- **Interactive Visualizations**: 15+ dynamic Plotly charts
- **Smart Filtering**: Filter by category and region in real-time
- **Responsive Design**: Works seamlessly on desktop and mobile
- **Production Ready**: Optimized performance with caching
- **Comprehensive Analytics**: Complete business insights at a glance

### 📊 Dashboard Sections

#### 1. **KPI Cards** - High-level business metrics
   - Total Revenue
   - Total Orders
   - Unique Customers
   - Average Order Value
   - Total Items Sold
   - Average Customer Rating

#### 2. **Revenue Analysis**
   - Daily revenue trend (line chart)
   - Monthly revenue performance (bar chart)
   - Revenue vs Orders comparison (dual-axis)
   - Discount impact analysis (stacked bar)

#### 3. **Category & Product Performance**
   - Revenue by category (horizontal bar)
   - Top 10 products by revenue
   - Category metrics comparison
   - Average order value analysis

#### 4. **Distribution Analysis**
   - Revenue distribution by region (pie chart)
   - Order distribution by category (pie chart)
   - Regional performance metrics
   - Category metrics table

#### 5. **Customer Analytics**
   - Top 15 customers by revenue
   - Customer rating distribution
   - Orders per customer analysis
   - Customer lifetime value insights

#### 6. **Payment Methods**
   - Revenue by payment method
   - Payment method usage distribution
   - Transaction count by method

#### 7. **Data Tables**
   - Category performance metrics
   - Top products details
   - Top customers ranking
   - Regional performance data

## 🛠️ Tech Stack

| Component | Technology |
|-----------|-----------|
| **Frontend** | Streamlit |
| **Visualization** | Plotly |
| **Data Processing** | Pandas, NumPy |
| **Python Version** | 3.8+ |
| **Deployment** | Streamlit Cloud, Heroku, AWS |

## 📋 Project Structure
ecommerce-bi-dashboard/ 
├── app.py # Main Streamlit application 
├── data_processor.py # Data cleaning and KPI calculation 
├── visualizations.py # Plotly chart creation 
├── requirements.txt # Python dependencies 
├── README.md # Documentation 
├── .gitignore

## Manual Installation
#### 1. Clone repository (if using Git)
git clone <repository-url>
cd ecommerce-bi-dashboard

#### 2. Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

#### 3. Install dependencies
pip install -r requirements.txt

#### 4. Run dashboard
streamlit run app.py

## Accessing the Dashboard
After starting, the dashboard will be available at: http://localhost:8501

## Sample Dataset
The dashboard includes a 100,000+ transaction sample dataset (2022-2024) with:
- 8 product categories
- 10,000 unique customers
- 500 products
- 5 geographic regions
- Multiple payment methods

## Performance Optimization
The dashboard uses several optimization techniques:
- @st.cache_resource: Cache data processing
- @st.cache_data: Cache filtered data
- Efficient Queries: Optimized pandas operations
- Lazy Loading: Charts load on demand
- Image Compression: Optimized visualizations

## ## Live Dashboard: 
https://e-commerce-business-intelligence-dashboard-shreeram.streamlit.app/


