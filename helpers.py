import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from typing import List, Dict, Any

def format_currency(amount: float) -> str:
    """Format number as currency"""
    return f"${amount:,.2f}"

def format_percentage(value: float) -> str:
    """Format number as percentage"""
    return f"{value:.1f}%"

def format_number(value: float) -> str:
    """Format number with commas"""
    return f"{value:,.0f}"

def get_color_palette() -> List[str]:
    """Get consistent color palette for charts"""
    return [
        '#1f77b4',  # blue
        '#ff7f0e',  # orange
        '#2ca02c',  # green
        '#d62728',  # red
        '#9467bd',  # purple
        '#8c564b',  # brown
        '#e377c2',  # pink
        '#7f7f7f',  # gray
        '#bcbd22',  # olive
        '#17becf'   # cyan
    ]

def calculate_growth_rate(current: float, previous: float) -> float:
    """Calculate growth rate between two values"""
    if previous == 0:
        return 0
    return ((current - previous) / previous) * 100

def get_date_range_options() -> List[Dict[str, str]]:
    """Get predefined date range options for filters"""
    return [
        {'label': 'Last 7 Days', 'value': '7d'},
        {'label': 'Last 30 Days', 'value': '30d'},
        {'label': 'Last 90 Days', 'value': '90d'},
        {'label': 'Last 6 Months', 'value': '6m'},
        {'label': 'Last Year', 'value': '1y'},
        {'label': 'Custom Range', 'value': 'custom'}
    ]

def get_date_range_from_option(option: str) -> tuple:
    """Get start and end dates from predefined option"""
    end_date = datetime.now()
    
    if option == '7d':
        start_date = end_date - timedelta(days=7)
    elif option == '30d':
        start_date = end_date - timedelta(days=30)
    elif option == '90d':
        start_date = end_date - timedelta(days=90)
    elif option == '6m':
        start_date = end_date - timedelta(days=180)
    elif option == '1y':
        start_date = end_date - timedelta(days=365)
    else:
        start_date = end_date - timedelta(days=30)  # default
    
    return start_date.strftime('%Y-%m-%d'), end_date.strftime('%Y-%m-%d')

def calculate_kpis(df: pd.DataFrame) -> Dict[str, Any]:
    """Calculate key performance indicators from data"""
    if df.empty:
        return {}
    
    kpis = {
        'total_revenue': df['sales_amount'].sum(),
        'total_orders': len(df),
        'avg_order_value': df['sales_amount'].mean(),
        'unique_customers': df['customer_id'].nunique(),
        'total_quantity': df['quantity'].sum()
    }
    
    # Calculate growth rates if we have historical data
    if len(df) > 1:
        # Simple growth calculation (could be enhanced with actual historical comparison)
        kpis['revenue_growth'] = 0  # Placeholder
        kpis['order_growth'] = 0    # Placeholder
    
    return kpis

def create_summary_cards_data(kpis: Dict[str, Any]) -> List[Dict[str, Any]]:
    """Create data for summary cards"""
    return [
        {
            'title': 'Total Revenue',
            'value': format_currency(kpis.get('total_revenue', 0)),
            'subtitle': 'All time sales',
            'icon': '💰',
            'color': 'success'
        },
        {
            'title': 'Total Orders',
            'value': format_number(kpis.get('total_orders', 0)),
            'subtitle': 'Number of transactions',
            'icon': '📦',
            'color': 'primary'
        },
        {
            'title': 'Avg Order Value',
            'value': format_currency(kpis.get('avg_order_value', 0)),
            'subtitle': 'Per transaction',
            'icon': '📊',
            'color': 'info'
        },
        {
            'title': 'Unique Customers',
            'value': format_number(kpis.get('unique_customers', 0)),
            'subtitle': 'Total customer base',
            'icon': '👥',
            'color': 'warning'
        }
    ]

def validate_date_range(start_date: str, end_date: str) -> bool:
    """Validate date range inputs"""
    try:
        start = datetime.strptime(start_date, '%Y-%m-%d')
        end = datetime.strptime(end_date, '%Y-%m-%d')
        return start <= end
    except ValueError:
        return False

def get_unique_values(df: pd.DataFrame, column: str) -> List[str]:
    """Get unique values from a dataframe column"""
    if df.empty or column not in df.columns:
        return []
    return sorted(df[column].unique().tolist())

def create_download_data(df: pd.DataFrame, filename: str) -> Dict[str, Any]:
    """Prepare data for download functionality"""
    return {
        'content': df.to_csv(index=False),
        'filename': filename,
        'type': 'text/csv'
    }

def calculate_trends(df: pd.DataFrame, date_column: str, value_column: str) -> Dict[str, float]:
    """Calculate trend indicators for time series data"""
    if df.empty or len(df) < 2:
        return {'trend': 0, 'slope': 0}
    
    # Sort by date
    df_sorted = df.sort_values(date_column)
    
    # Calculate simple linear trend
    x = np.arange(len(df_sorted))
    y = df_sorted[value_column].values
    
    # Linear regression
    slope, intercept = np.polyfit(x, y, 1)
    
    # Calculate trend percentage
    first_value = y[0]
    last_value = y[-1]
    trend = ((last_value - first_value) / first_value) * 100 if first_value != 0 else 0
    
    return {
        'trend': trend,
        'slope': slope
    }
