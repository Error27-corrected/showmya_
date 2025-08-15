import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
from typing import Dict, List, Optional
from utils.helpers import get_color_palette, format_currency, format_percentage

def create_sales_trend_chart(df: pd.DataFrame) -> go.Figure:
    """Create sales trend line chart"""
    if df.empty:
        return go.Figure().add_annotation(text="No data available", xref="paper", yref="paper")
    
    # Group by date and sum sales
    daily_sales = df.groupby('date')['sales_amount'].sum().reset_index()
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=daily_sales['date'],
        y=daily_sales['sales_amount'],
        mode='lines+markers',
        name='Daily Sales',
        line=dict(color='#1f77b4', width=3),
        marker=dict(size=6),
        hovertemplate='<b>Date:</b> %{x}<br>' +
                     '<b>Sales:</b> $%{y:,.2f}<br>' +
                     '<extra></extra>'
    ))
    
    fig.update_layout(
        title='Sales Trend Over Time',
        xaxis_title='Date',
        yaxis_title='Sales Amount ($)',
        hovermode='x unified',
        template='plotly_white',
        height=400,
        margin=dict(l=50, r=50, t=80, b=50)
    )
    
    return fig

def create_category_pie_chart(df: pd.DataFrame) -> go.Figure:
    """Create pie chart for sales by category"""
    if df.empty:
        return go.Figure().add_annotation(text="No data available", xref="paper", yref="paper")
    
    category_sales = df.groupby('category')['sales_amount'].sum().reset_index()
    colors = get_color_palette()
    
    fig = go.Figure(data=[go.Pie(
        labels=category_sales['category'],
        values=category_sales['sales_amount'],
        hole=0.4,
        marker_colors=colors[:len(category_sales)],
        hovertemplate='<b>%{label}</b><br>' +
                     'Sales: $%{value:,.2f}<br>' +
                     'Percentage: %{percent:.1%}<br>' +
                     '<extra></extra>'
    )])
    
    fig.update_layout(
        title='Sales Distribution by Category',
        template='plotly_white',
        height=400,
        margin=dict(l=50, r=50, t=80, b=50),
        showlegend=True,
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
    )
    
    return fig

def create_region_bar_chart(df: pd.DataFrame) -> go.Figure:
    """Create bar chart for sales by region"""
    if df.empty:
        return go.Figure().add_annotation(text="No data available", xref="paper", yref="paper")
    
    region_sales = df.groupby('region')['sales_amount'].sum().reset_index()
    region_sales = region_sales.sort_values('sales_amount', ascending=True)
    
    fig = go.Figure()
    
    fig.add_trace(go.Bar(
        x=region_sales['sales_amount'],
        y=region_sales['region'],
        orientation='h',
        marker_color='#2ca02c',
        hovertemplate='<b>%{y}</b><br>' +
                     'Sales: $%{x:,.2f}<br>' +
                     '<extra></extra>'
    ))
    
    fig.update_layout(
        title='Sales by Region',
        xaxis_title='Sales Amount ($)',
        yaxis_title='Region',
        template='plotly_white',
        height=400,
        margin=dict(l=50, r=50, t=80, b=50)
    )
    
    return fig

def create_customer_demographics_chart(df: pd.DataFrame) -> go.Figure:
    """Create demographics analysis chart"""
    if df.empty:
        return go.Figure().add_annotation(text="No data available", xref="paper", yref="paper")
    
    # Age distribution
    age_bins = [0, 25, 35, 45, 55, 100]
    age_labels = ['18-25', '26-35', '36-45', '46-55', '55+']
    
    df['age_group'] = pd.cut(df['age'], bins=age_bins, labels=age_labels, right=False)
    age_dist = df['age_group'].value_counts().reset_index()
    age_dist.columns = ['Age Group', 'Count']
    
    fig = go.Figure()
    
    fig.add_trace(go.Bar(
        x=age_dist['Age Group'],
        y=age_dist['Count'],
        marker_color='#ff7f0e',
        hovertemplate='<b>%{x}</b><br>' +
                     'Customers: %{y}<br>' +
                     '<extra></extra>'
    ))
    
    fig.update_layout(
        title='Customer Age Distribution',
        xaxis_title='Age Group',
        yaxis_title='Number of Customers',
        template='plotly_white',
        height=400,
        margin=dict(l=50, r=50, t=80, b=50)
    )
    
    return fig

def create_income_vs_sales_scatter(df: pd.DataFrame) -> go.Figure:
    """Create scatter plot of income level vs sales"""
    if df.empty:
        return go.Figure().add_annotation(text="No data available", xref="paper", yref="paper")
    
    # Create income level mapping
    income_mapping = {'Low': 1, 'Medium': 2, 'High': 3}
    df['income_numeric'] = df['income_level'].map(income_mapping)
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=df['income_numeric'],
        y=df['sales_amount'],
        mode='markers',
        marker=dict(
            size=8,
            color=df['sales_amount'],
            colorscale='Viridis',
            showscale=True,
            colorbar=dict(title="Sales Amount")
        ),
        text=df['name'],
        hovertemplate='<b>%{text}</b><br>' +
                     'Income Level: %{x}<br>' +
                     'Sales: $%{y:,.2f}<br>' +
                     '<extra></extra>'
    ))
    
    fig.update_layout(
        title='Sales vs Income Level',
        xaxis_title='Income Level (1=Low, 2=Medium, 3=High)',
        yaxis_title='Sales Amount ($)',
        template='plotly_white',
        height=400,
        margin=dict(l=50, r=50, t=80, b=50)
    )
    
    return fig

def create_product_performance_chart(df: pd.DataFrame) -> go.Figure:
    """Create product performance comparison chart"""
    if df.empty:
        return go.Figure().add_annotation(text="No data available", xref="paper", yref="paper")
    
    product_performance = df.groupby('product').agg({
        'sales_amount': 'sum',
        'quantity': 'sum',
        'customer_id': 'nunique'
    }).reset_index()
    
    product_performance.columns = ['Product', 'Total Sales', 'Total Quantity', 'Unique Customers']
    product_performance = product_performance.sort_values('Total Sales', ascending=False).head(10)
    
    fig = go.Figure()
    
    fig.add_trace(go.Bar(
        x=product_performance['Product'],
        y=product_performance['Total Sales'],
        marker_color='#9467bd',
        hovertemplate='<b>%{x}</b><br>' +
                     'Sales: $%{y:,.2f}<br>' +
                     '<extra></extra>'
    ))
    
    fig.update_layout(
        title='Top 10 Products by Sales',
        xaxis_title='Product',
        yaxis_title='Total Sales ($)',
        template='plotly_white',
        height=400,
        margin=dict(l=50, r=50, t=80, b=50),
        xaxis_tickangle=-45
    )
    
    return fig

def create_heatmap_chart(df: pd.DataFrame) -> go.Figure:
    """Create heatmap for sales by category and region"""
    if df.empty:
        return go.Figure().add_annotation(text="No data available", xref="paper", yref="paper")
    
    # Create pivot table
    heatmap_data = df.pivot_table(
        values='sales_amount',
        index='category',
        columns='region',
        aggfunc='sum',
        fill_value=0
    )
    
    fig = go.Figure(data=go.Heatmap(
        z=heatmap_data.values,
        x=heatmap_data.columns,
        y=heatmap_data.index,
        colorscale='Blues',
        hovertemplate='<b>Category:</b> %{y}<br>' +
                     '<b>Region:</b> %{x}<br>' +
                     '<b>Sales:</b> $%{z:,.2f}<br>' +
                     '<extra></extra>'
    ))
    
    fig.update_layout(
        title='Sales Heatmap: Category vs Region',
        xaxis_title='Region',
        yaxis_title='Category',
        template='plotly_white',
        height=400,
        margin=dict(l=50, r=50, t=80, b=50)
    )
    
    return fig

def create_summary_metrics_chart(kpis: Dict) -> go.Figure:
    """Create summary metrics visualization"""
    metrics = [
        kpis.get('total_revenue', 0),
        kpis.get('total_orders', 0),
        kpis.get('avg_order_value', 0),
        kpis.get('unique_customers', 0)
    ]
    
    labels = ['Revenue', 'Orders', 'Avg Order', 'Customers']
    colors = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728']
    
    fig = go.Figure()
    
    fig.add_trace(go.Bar(
        x=labels,
        y=metrics,
        marker_color=colors,
        hovertemplate='<b>%{x}</b><br>' +
                     'Value: %{y:,.0f}<br>' +
                     '<extra></extra>'
    ))
    
    fig.update_layout(
        title='Key Performance Indicators',
        yaxis_title='Value',
        template='plotly_white',
        height=300,
        margin=dict(l=50, r=50, t=80, b=50)
    )
    
    return fig
