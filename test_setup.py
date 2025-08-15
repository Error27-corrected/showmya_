#!/usr/bin/env python3
"""
Test script to verify the Interactive Data Visualization Dashboard setup.
Run this script to check if all components are working correctly.
"""

import sys
import os

def test_imports():
    """Test if all required packages can be imported"""
    print("🔍 Testing package imports...")
    
    try:
        import pandas as pd
        print("✅ pandas imported successfully")
    except ImportError as e:
        print(f"❌ pandas import failed: {e}")
        return False
    
    try:
        import plotly
        print("✅ plotly imported successfully")
    except ImportError as e:
        print(f"❌ plotly import failed: {e}")
        return False
    
    try:
        import dash
        print("✅ dash imported successfully")
    except ImportError as e:
        print(f"❌ dash import failed: {e}")
        return False
    
    try:
        import dash_bootstrap_components as dbc
        print("✅ dash-bootstrap-components imported successfully")
    except ImportError as e:
        print(f"❌ dash-bootstrap-components import failed: {e}")
        return False
    
    try:
        import numpy as np
        print("✅ numpy imported successfully")
    except ImportError as e:
        print(f"❌ numpy import failed: {e}")
        return False
    
    return True

def test_data_files():
    """Test if data files exist and are readable"""
    print("\n📁 Testing data files...")
    
    data_files = [
        "data/sales_data.csv",
        "data/customer_data.csv"
    ]
    
    for file_path in data_files:
        if os.path.exists(file_path):
            try:
                import pandas as pd
                df = pd.read_csv(file_path)
                print(f"✅ {file_path} - {len(df)} rows loaded successfully")
            except Exception as e:
                print(f"❌ {file_path} - Error reading file: {e}")
                return False
        else:
            print(f"❌ {file_path} - File not found")
            return False
    
    return True

def test_custom_modules():
    """Test if custom modules can be imported"""
    print("\n🔧 Testing custom modules...")
    
    try:
        from utils.data_loader import data_loader
        print("✅ data_loader imported successfully")
    except ImportError as e:
        print(f"❌ data_loader import failed: {e}")
        return False
    
    try:
        from utils.helpers import format_currency, format_number
        print("✅ helpers imported successfully")
    except ImportError as e:
        print(f"❌ helpers import failed: {e}")
        return False
    
    try:
        from components.charts import create_sales_trend_chart
        print("✅ charts imported successfully")
    except ImportError as e:
        print(f"❌ charts import failed: {e}")
        return False
    
    try:
        from components.filters import create_date_range_filter
        print("✅ filters imported successfully")
    except ImportError as e:
        print(f"❌ filters import failed: {e}")
        return False
    
    return True

def test_data_loading():
    """Test data loading functionality"""
    print("\n📊 Testing data loading...")
    
    try:
        from utils.data_loader import data_loader
        
        # Test sales data loading
        sales_df = data_loader.load_sales_data()
        if not sales_df.empty:
            print(f"✅ Sales data loaded - {len(sales_df)} records")
        else:
            print("❌ Sales data is empty")
            return False
        
        # Test customer data loading
        customer_df = data_loader.load_customer_data()
        if not customer_df.empty:
            print(f"✅ Customer data loaded - {len(customer_df)} records")
        else:
            print("❌ Customer data is empty")
            return False
        
        # Test merged data
        merged_df = data_loader.get_merged_data()
        if not merged_df.empty:
            print(f"✅ Merged data created - {len(merged_df)} records")
        else:
            print("❌ Merged data is empty")
            return False
        
        return True
        
    except Exception as e:
        print(f"❌ Data loading failed: {e}")
        return False

def test_chart_creation():
    """Test chart creation functionality"""
    print("\n📈 Testing chart creation...")
    
    try:
        from utils.data_loader import data_loader
        from components.charts import create_sales_trend_chart, create_category_pie_chart
        
        # Load test data
        sales_df = data_loader.load_sales_data()
        
        # Test sales trend chart
        fig1 = create_sales_trend_chart(sales_df)
        print("✅ Sales trend chart created successfully")
        
        # Test category pie chart
        fig2 = create_category_pie_chart(sales_df)
        print("✅ Category pie chart created successfully")
        
        return True
        
    except Exception as e:
        print(f"❌ Chart creation failed: {e}")
        return False

def main():
    """Main test function"""
    print("🚀 Interactive Data Visualization Dashboard - Setup Test")
    print("=" * 60)
    
    tests = [
        ("Package Imports", test_imports),
        ("Data Files", test_data_files),
        ("Custom Modules", test_custom_modules),
        ("Data Loading", test_data_loading),
        ("Chart Creation", test_chart_creation)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        try:
            if test_func():
                passed += 1
            else:
                print(f"❌ {test_name} test failed")
        except Exception as e:
            print(f"❌ {test_name} test failed with exception: {e}")
    
    print("\n" + "=" * 60)
    print(f"📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! The dashboard is ready to run.")
        print("\n📋 Next steps:")
        print("1. Install dependencies: pip install -r requirements.txt")
        print("2. Run the dashboard: python app.py")
        print("3. Open browser: http://localhost:8050")
    else:
        print("⚠️  Some tests failed. Please check the errors above.")
        print("\n🔧 Troubleshooting:")
        print("1. Make sure Python 3.8+ is installed")
        print("2. Install dependencies: pip install -r requirements.txt")
        print("3. Check that all files are in the correct locations")
    
    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
