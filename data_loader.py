import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import requests
import json
from typing import Dict, List, Optional
import os

class DataLoader:
    """Data loader class for handling multiple data sources"""
    
    def __init__(self):
        self.sales_data = None
        self.customer_data = None
        self.market_data = None
        
    def load_sales_data(self, file_path: str = "data/sales_data.csv") -> pd.DataFrame:
        """Load sales data from CSV file"""
        try:
            df = pd.read_csv(file_path)
            df['date'] = pd.to_datetime(df['date'])
            df['month'] = df['date'].dt.month
            df['year'] = df['date'].dt.year
            df['day_of_week'] = df['date'].dt.day_name()
            self.sales_data = df
            return df
        except Exception as e:
            print(f"Error loading sales data: {e}")
            return pd.DataFrame()
    
    def load_customer_data(self, file_path: str = "data/customer_data.csv") -> pd.DataFrame:
        """Load customer data from CSV file"""
        try:
            df = pd.read_csv(file_path)
            df['join_date'] = pd.to_datetime(df['join_date'])
            self.customer_data = df
            return df
        except Exception as e:
            print(f"Error loading customer data: {e}")
            return pd.DataFrame()
    
    def load_market_data(self) -> pd.DataFrame:
        """Load market data from API (simulated)"""
        try:
            # Simulate API call with mock data
            dates = pd.date_range(start='2024-01-01', end='2024-01-30', freq='D')
            market_data = []
            
            for date in dates:
                market_data.append({
                    'date': date,
                    'market_index': np.random.normal(100, 5),
                    'trading_volume': np.random.randint(1000000, 5000000),
                    'volatility': np.random.uniform(0.1, 0.3)
                })
            
            df = pd.DataFrame(market_data)
            self.market_data = df
            return df
        except Exception as e:
            print(f"Error loading market data: {e}")
            return pd.DataFrame()
    
    def get_merged_data(self) -> pd.DataFrame:
        """Merge sales and customer data"""
        if self.sales_data is None:
            self.load_sales_data()
        if self.customer_data is None:
            self.load_customer_data()
            
        if not self.sales_data.empty and not self.customer_data.empty:
            return pd.merge(self.sales_data, self.customer_data, on='customer_id', how='left')
        return pd.DataFrame()
    
    def get_filtered_data(self, 
                         start_date: Optional[str] = None,
                         end_date: Optional[str] = None,
                         category: Optional[str] = None,
                         region: Optional[str] = None,
                         income_level: Optional[str] = None) -> pd.DataFrame:
        """Get filtered data based on parameters"""
        df = self.get_merged_data()
        
        if df.empty:
            return df
            
        if start_date:
            df = df[df['date'] >= pd.to_datetime(start_date)]
        if end_date:
            df = df[df['date'] <= pd.to_datetime(end_date)]
        if category:
            df = df[df['category'] == category]
        if region:
            df = df[df['region'] == region]
        if income_level:
            df = df[df['income_level'] == income_level]
            
        return df
    
    def get_summary_stats(self) -> Dict:
        """Get summary statistics for the dashboard"""
        sales_df = self.sales_data if self.sales_data is not None else self.load_sales_data()
        customer_df = self.customer_data if self.customer_data is not None else self.load_customer_data()
        
        if sales_df.empty:
            return {}
            
        stats = {
            'total_sales': sales_df['sales_amount'].sum(),
            'total_orders': len(sales_df),
            'avg_order_value': sales_df['sales_amount'].mean(),
            'total_customers': len(customer_df) if not customer_df.empty else 0,
            'top_category': sales_df['category'].value_counts().index[0] if len(sales_df) > 0 else 'N/A',
            'top_region': sales_df['region'].value_counts().index[0] if len(sales_df) > 0 else 'N/A'
        }
        
        return stats
    
    def get_time_series_data(self, freq: str = 'D') -> pd.DataFrame:
        """Get time series data for trend analysis"""
        sales_df = self.sales_data if self.sales_data is not None else self.load_sales_data()
        
        if sales_df.empty:
            return pd.DataFrame()
            
        # Group by date and aggregate
        time_series = sales_df.groupby('date').agg({
            'sales_amount': 'sum',
            'quantity': 'sum',
            'customer_id': 'nunique'
        }).reset_index()
        
        time_series.columns = ['date', 'total_sales', 'total_quantity', 'unique_customers']
        
        return time_series
    
    def get_category_breakdown(self) -> pd.DataFrame:
        """Get sales breakdown by category"""
        sales_df = self.sales_data if self.sales_data is not None else self.load_sales_data()
        
        if sales_df.empty:
            return pd.DataFrame()
            
        category_breakdown = sales_df.groupby('category').agg({
            'sales_amount': 'sum',
            'quantity': 'sum',
            'customer_id': 'nunique'
        }).reset_index()
        
        category_breakdown.columns = ['category', 'total_sales', 'total_quantity', 'unique_customers']
        category_breakdown['sales_percentage'] = (category_breakdown['total_sales'] / category_breakdown['total_sales'].sum()) * 100
        
        return category_breakdown
    
    def get_region_breakdown(self) -> pd.DataFrame:
        """Get sales breakdown by region"""
        sales_df = self.sales_data if self.sales_data is not None else self.load_sales_data()
        
        if sales_df.empty:
            return pd.DataFrame()
            
        region_breakdown = sales_df.groupby('region').agg({
            'sales_amount': 'sum',
            'quantity': 'sum',
            'customer_id': 'nunique'
        }).reset_index()
        
        region_breakdown.columns = ['region', 'total_sales', 'total_quantity', 'unique_customers']
        region_breakdown['sales_percentage'] = (region_breakdown['total_sales'] / region_breakdown['total_sales'].sum()) * 100
        
        return region_breakdown

# Global data loader instance
data_loader = DataLoader()
