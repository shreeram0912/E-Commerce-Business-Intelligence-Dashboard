"""
Visualizations Module for Streamlit Dashboard
Creates all Plotly charts for the e-commerce dashboard
"""

import plotly.graph_objects as go
import plotly.express as px
import pandas as pd


class StreamlitVisualizations:
    """Create visualizations for Streamlit dashboard"""
    
    @staticmethod
    def revenue_trend(daily_sales):
        """Line chart for daily revenue trend"""
        fig = go.Figure()
        
        fig.add_trace(go.Scatter(
            x=daily_sales['Date'],
            y=daily_sales['Revenue'],
            mode='lines',
            name='Revenue',
            line=dict(color='#1f77b4', width=3),
            fill='tozeroy',
            fillcolor='rgba(31, 119, 180, 0.2)',
            hovertemplate='<b>%{x|%Y-%m-%d}</b><br>Revenue: $%{y:,.0f}<extra></extra>'
        ))
        
        fig.update_layout(
            title='Daily Revenue Trend',
            xaxis_title='Date',
            yaxis_title='Revenue ($)',
            hovermode='x unified',
            template='plotly_white',
            height=400,
            margin=dict(l=50, r=50, t=60, b=50),
            font=dict(size=11)
        )
        
        return fig
    
    @staticmethod
    def monthly_revenue(monthly_sales):
        """Bar chart for monthly revenue"""
        fig = go.Figure()
        
        fig.add_trace(go.Bar(
            x=monthly_sales['YearMonth'],
            y=monthly_sales['Revenue'],
            marker=dict(
                color=monthly_sales['Revenue'],
                colorscale='Viridis',
                showscale=True,
                colorbar=dict(title='Revenue ($)')
            ),
            text=[f"${x:,.0f}" for x in monthly_sales['Revenue']],
            textposition='outside',
            hovertemplate='<b>%{x}</b><br>Revenue: $%{y:,.0f}<extra></extra>'
        ))
        
        fig.update_layout(
            title='Monthly Revenue Performance',
            xaxis_title='Month',
            yaxis_title='Revenue ($)',
            hovermode='x unified',
            template='plotly_white',
            height=400,
            margin=dict(l=50, r=50, t=60, b=50),
            xaxis_tickangle=-45,
            font=dict(size=11)
        )
        
        return fig
    
    @staticmethod
    def category_revenue(category_stats):
        """Horizontal bar chart for category revenue"""
        fig = go.Figure()
        
        category_sorted = category_stats.sort_values('Revenue', ascending=True)
        
        fig.add_trace(go.Bar(
            y=category_sorted['category'],
            x=category_sorted['Revenue'],
            orientation='h',
            marker=dict(
                color=category_sorted['Revenue'],
                colorscale='Plasma',
                showscale=False
            ),
            text=[f"${x:,.0f}" for x in category_sorted['Revenue']],
            textposition='outside',
            hovertemplate='<b>%{y}</b><br>Revenue: $%{x:,.0f}<br>Orders: ' + 
                         category_sorted['Orders'].astype(str) + '<extra></extra>'
        ))
        
        fig.update_layout(
            title='Revenue by Category',
            xaxis_title='Revenue ($)',
            yaxis_title='Category',
            hovermode='y unified',
            template='plotly_white',
            height=400,
            margin=dict(l=150, r=50, t=60, b=50),
            font=dict(size=11)
        )
        
        return fig
    
    @staticmethod
    def top_products(product_stats):
        """Top products by revenue"""
        top_10 = product_stats.head(10).sort_values('Revenue', ascending=True)
        
        fig = go.Figure()
        
        fig.add_trace(go.Bar(
            y=top_10['product_name'],
            x=top_10['Revenue'],
            orientation='h',
            marker=dict(
                color=top_10['Revenue'],
                colorscale='Teal',
                showscale=False
            ),
            text=[f"${x:,.0f}" for x in top_10['Revenue']],
            textposition='outside',
            hovertemplate='<b>%{y}</b><br>Revenue: $%{x:,.0f}<extra></extra>'
        ))
        
        fig.update_layout(
            title='Top 10 Products by Revenue',
            xaxis_title='Revenue ($)',
            yaxis_title='Product',
            hovermode='y unified',
            template='plotly_white',
            height=400,
            margin=dict(l=200, r=50, t=60, b=50),
            font=dict(size=11)
        )
        
        return fig
    
    @staticmethod
    def revenue_vs_orders(daily_sales):
        """Dual-axis chart: revenue vs orders"""
        fig = go.Figure()
        
        fig.add_trace(go.Scatter(
            x=daily_sales['Date'],
            y=daily_sales['Revenue'],
            name='Revenue',
            line=dict(color='#1f77b4', width=2),
            yaxis='y1',
            hovertemplate='<b>%{x|%Y-%m-%d}</b><br>Revenue: $%{y:,.0f}<extra></extra>'
        ))
        
        fig.add_trace(go.Scatter(
            x=daily_sales['Date'],
            y=daily_sales['Orders'],
            name='Orders',
            line=dict(color='#ff7f0e', width=2, dash='dash'),
            yaxis='y2',
            hovertemplate='<b>%{x|%Y-%m-%d}</b><br>Orders: %{y:,}<extra></extra>'
        ))
        
        fig.update_layout(
            title='Revenue vs Orders Over Time',
            xaxis=dict(title='Date'),
            yaxis=dict(
                title = dict(
                    text = 'Revenue ($)',
                    font = dict(color='#1f77b4')
                ),
                tickfont = dict(color='#1f77b4') 
            ),
            yaxis2=dict(
                title = dict(
                    text = 'Number of Orders',
                    font = dict(color='#ff7f0e')
                ),
                tickfont = dict(color='#ff7f0e'),
                overlaying = 'y',
                side = 'right'
            ),
            hovermode='x unified',
            template='plotly_white',
            height=400,
            margin=dict(l=50, r=80, t=60, b=50),
            font=dict(size=11),
            legend=dict(x=0.01, y=0.99)
        )
        
        return fig
    
    @staticmethod
    def region_distribution(regional_stats):
        """Pie chart for regional revenue distribution"""
        fig = go.Figure(data=[go.Pie(
            labels=regional_stats['region'],
            values=regional_stats['Revenue'],
            hole=0.3,
            textposition='inside',
            textinfo='label+percent',
            hovertemplate='<b>%{label}</b><br>Revenue: $%{value:,.0f}<br>Percentage: %{percent}<extra></extra>'
        )])
        
        fig.update_layout(
            title='Revenue Distribution by Region',
            template='plotly_white',
            height=400,
            margin=dict(l=50, r=50, t=60, b=50),
            font=dict(size=11)
        )
        
        return fig
    
    @staticmethod
    def orders_by_category(category_stats):
        """Pie chart for orders distribution by category"""
        fig = go.Figure(data=[go.Pie(
            labels=category_stats['category'],
            values=category_stats['Orders'],
            textposition='inside',
            textinfo='label+percent',
            hovertemplate='<b>%{label}</b><br>Orders: %{value:,}<br>Percentage: %{percent}<extra></extra>'
        )])
        
        fig.update_layout(
            title='Order Distribution by Category',
            template='plotly_white',
            height=400,
            margin=dict(l=50, r=50, t=60, b=50),
            font=dict(size=11)
        )
        
        return fig
    
    @staticmethod
    def top_customers_chart(customer_stats):
        """Bar chart for top customers"""
        customer_sorted = customer_stats.sort_values('Total_Revenue', ascending=True)
        
        fig = go.Figure()
        
        fig.add_trace(go.Bar(
            y=customer_sorted['Customer_ID'].astype(str),
            x=customer_sorted['Total_Revenue'],
            orientation='h',
            marker=dict(
                color=customer_sorted['Total_Revenue'],
                colorscale='Greens',
                showscale=False
            ),
            text=[f"${x:,.0f}" for x in customer_sorted['Total_Revenue']],
            textposition='outside',
            hovertemplate='<b>Customer %{y}</b><br>Revenue: $%{x:,.0f}<br>Orders: ' + 
                         customer_sorted['Orders'].astype(str) + '<extra></extra>'
        ))
        
        fig.update_layout(
            title='Top 15 Customers by Revenue',
            xaxis_title='Revenue ($)',
            yaxis_title='Customer ID',
            hovermode='y unified',
            template='plotly_white',
            height=400,
            margin=dict(l=100, r=50, t=60, b=50),
            font=dict(size=11)
        )
        
        return fig
    
    @staticmethod
    def category_metrics_box(category_stats):
        """Create box plot for category comparison"""
        fig = go.Figure()
        
        for category in category_stats['category']:
            avg_val = category_stats[category_stats['category'] == category]['Avg_Order_Value'].values[0]
            fig.add_trace(go.Box(
                y=[avg_val],
                name=category,
                boxmean='sd'
            ))
        
        fig.update_layout(
            title='Average Order Value by Category',
            yaxis_title='Average Order Value ($)',
            template='plotly_white',
            height=400,
            margin=dict(l=50, r=50, t=60, b=50),
            font=dict(size=11),
            showlegend=False
        )
        
        return fig
    
    @staticmethod
    def payment_method_distribution(payment_data):
        """Bar chart for payment method usage"""
        fig = go.Figure()
        
        fig.add_trace(go.Bar(
            x=payment_data['Payment_Method'],
            y=payment_data['Revenue'],
            marker=dict(
                color=payment_data['Revenue'],
                colorscale='Blues',
                showscale=False
            ),
            text=[f"${x:,.0f}" for x in payment_data['Revenue']],
            textposition='outside',
            hovertemplate='<b>%{x}</b><br>Revenue: $%{y:,.0f}<br>Orders: ' + 
                         payment_data['Orders'].astype(str) + '<extra></extra>'
        ))
        
        fig.update_layout(
            title='Revenue by Payment Method',
            xaxis_title='Payment Method',
            yaxis_title='Revenue ($)',
            template='plotly_white',
            height=400,
            margin=dict(l=50, r=50, t=60, b=50),
            font=dict(size=11)
        )
        
        return fig
    
    @staticmethod
    def discount_impact(monthly_sales):
        """Stacked bar chart for discount impact"""
        fig = go.Figure()
        
        monthly_sales = monthly_sales.copy()
        monthly_sales['Net_Revenue'] = (
            monthly_sales['Revenue'] - monthly_sales['Discounts']
        )
        
        fig.add_trace(go.Bar(
            x=monthly_sales['YearMonth'],
            y=monthly_sales['Net_Revenue'],
            name='Net Revenue',
            marker_color='#3498db'
        ))
        
        fig.add_trace(go.Bar(
            x=monthly_sales['YearMonth'],
            y=monthly_sales['Discounts'],
            name='Discounts',
            marker_color='#e74c3c'
        ))
        
        fig.update_layout(
            title='Revenue vs Discounts Impact',
            xaxis_title='Month',
            yaxis_title='Amount ($)',
            barmode='stack',
            hovermode='x unified',
            template='plotly_white',
            height=400,
            margin=dict(l=50, r=50, t=60, b=50),
            xaxis_tickangle=-45,
            font=dict(size=11)
        )
        
        return fig
    
    @staticmethod
    def rating_distribution(df):
        """Histogram for customer ratings distribution"""
        fig = go.Figure(data=[
            go.Histogram(
                x=df['customer_rating'],
                nbinsx=20,
                marker_color='#9b59b6',
                opacity=0.7,
                hovertemplate='Rating: %{x:.2f}<br>Count: %{y}<extra></extra>'
            )
        ])
        
        fig.update_layout(
            title='Customer Rating Distribution',
            xaxis_title='Rating (1-5)',
            yaxis_title='Frequency',
            template='plotly_white',
            height=400,
            margin=dict(l=50, r=50, t=60, b=50),
            font=dict(size=11),
            showlegend=False
        )
        
        return fig


if __name__ == "__main__":
    from data_processor import ECommerceDataProcessor
    
    processor = ECommerceDataProcessor()
    processor.process_all()
    
    viz = StreamlitVisualizations()
    fig = viz.revenue_trend(processor.daily_sales)
    fig.show()
