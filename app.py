import dash
from dash import dcc, html, Input, Output, State, callback_context
import dash_bootstrap_components as dbc
import plotly.graph_objects as go
import pandas as pd
from datetime import datetime, timedelta
import base64
import io

# Import our custom modules
from utils.data_loader import data_loader
from utils.helpers import (
    format_currency, format_number, get_date_range_from_option,
    calculate_kpis, create_summary_cards_data, validate_date_range
)
from components.charts import (
    create_sales_trend_chart, create_category_pie_chart, create_region_bar_chart,
    create_customer_demographics_chart, create_income_vs_sales_scatter,
    create_product_performance_chart, create_heatmap_chart
)
from components.filters import (
    create_filter_sidebar, create_main_content_area
)

# Initialize the Dash app
app = dash.Dash(
    __name__,
    external_stylesheets=[dbc.themes.BOOTSTRAP],
    suppress_callback_exceptions=True
)

# Load initial data
data_loader.load_sales_data()
data_loader.load_customer_data()
data_loader.load_market_data()

# Get unique values for filters
sales_df = data_loader.sales_data
customer_df = data_loader.customer_data

categories = sorted(sales_df['category'].unique().tolist()) if not sales_df.empty else []
regions = sorted(sales_df['region'].unique().tolist()) if not sales_df.empty else []

# App layout
app.layout = dbc.Container([
    # Header
    dbc.Row([
        dbc.Col([
            html.H1("📊 Interactive Data Visualization Dashboard", 
                   className="text-center text-primary mb-4"),
            html.P("Explore sales data, customer insights, and market trends with interactive visualizations",
                   className="text-center text-muted mb-4")
        ])
    ]),
    
    # Main content
    dbc.Row([
        # Sidebar with filters
        create_filter_sidebar(categories, regions),
        
        # Main content area
        create_main_content_area()
    ]),
    
    # Hidden divs for storing data
    dcc.Store(id='filtered-data-store'),
    dcc.Store(id='kpis-store'),
    
    # Loading components
    dcc.Loading(id="loading-1", type="default"),
    dcc.Loading(id="loading-2", type="default"),
    
], fluid=True, className="py-4")

# Callback to handle date range selection
@app.callback(
    Output('custom-date-container', 'children'),
    Input('date-range-dropdown', 'value')
)
def toggle_custom_date_picker(selected_range):
    if selected_range == 'custom':
        return dcc.DatePickerRange(
            id='date-picker-range',
            start_date_placeholder_text="Start Date",
            end_date_placeholder_text="End Date",
            calendar_orientation='horizontal'
        )
    return []

# Callback to filter data based on all filters
@app.callback(
    Output('filtered-data-store', 'data'),
    Output('kpis-store', 'data'),
    Input('date-range-dropdown', 'value'),
    Input('date-picker-range', 'start_date'),
    Input('date-picker-range', 'end_date'),
    Input('category-filter', 'value'),
    Input('region-filter', 'value'),
    Input('income-filter', 'value'),
    Input('refresh-button', 'n_clicks')
)
def filter_data(date_range, start_date, end_date, category, region, income_level, refresh_clicks):
    # Get filtered data
    if date_range == 'custom' and start_date and end_date:
        filtered_df = data_loader.get_filtered_data(
            start_date=start_date,
            end_date=end_date,
            category=category if category != 'all' else None,
            region=region if region != 'all' else None,
            income_level=income_level if income_level != 'all' else None
        )
    else:
        # Use predefined date range
        start_date, end_date = get_date_range_from_option(date_range)
        filtered_df = data_loader.get_filtered_data(
            start_date=start_date,
            end_date=end_date,
            category=category if category != 'all' else None,
            region=region if region != 'all' else None,
            income_level=income_level if income_level != 'all' else None
        )
    
    # Calculate KPIs
    kpis = calculate_kpis(filtered_df)
    
    return filtered_df.to_dict('records'), kpis

# Callback to update summary cards
@app.callback(
    Output('total-revenue', 'children'),
    Output('total-orders', 'children'),
    Output('avg-order-value', 'children'),
    Output('unique-customers', 'children'),
    Input('kpis-store', 'data')
)
def update_summary_cards(kpis_data):
    if not kpis_data:
        return "$0", "0", "$0", "0"
    
    return (
        format_currency(kpis_data.get('total_revenue', 0)),
        format_number(kpis_data.get('total_orders', 0)),
        format_currency(kpis_data.get('avg_order_value', 0)),
        format_number(kpis_data.get('unique_customers', 0))
    )

# Callback to update sales trend chart
@app.callback(
    Output('sales-trend-chart', 'figure'),
    Input('filtered-data-store', 'data'),
    Input('chart-type-selector', 'value')
)
def update_sales_trend_chart(filtered_data, chart_type):
    if not filtered_data:
        return go.Figure().add_annotation(text="No data available", xref="paper", yref="paper")
    
    df = pd.DataFrame(filtered_data)
    return create_sales_trend_chart(df)

# Callback to update category pie chart
@app.callback(
    Output('category-pie-chart', 'figure'),
    Input('filtered-data-store', 'data')
)
def update_category_pie_chart(filtered_data):
    if not filtered_data:
        return go.Figure().add_annotation(text="No data available", xref="paper", yref="paper")
    
    df = pd.DataFrame(filtered_data)
    return create_category_pie_chart(df)

# Callback to update region bar chart
@app.callback(
    Output('region-bar-chart', 'figure'),
    Input('filtered-data-store', 'data')
)
def update_region_bar_chart(filtered_data):
    if not filtered_data:
        return go.Figure().add_annotation(text="No data available", xref="paper", yref="paper")
    
    df = pd.DataFrame(filtered_data)
    return create_region_bar_chart(df)

# Callback to update demographics chart
@app.callback(
    Output('demographics-chart', 'figure'),
    Input('filtered-data-store', 'data')
)
def update_demographics_chart(filtered_data):
    if not filtered_data:
        return go.Figure().add_annotation(text="No data available", xref="paper", yref="paper")
    
    df = pd.DataFrame(filtered_data)
    return create_customer_demographics_chart(df)

# Callback to update income vs sales scatter
@app.callback(
    Output('income-sales-scatter', 'figure'),
    Input('filtered-data-store', 'data')
)
def update_income_sales_scatter(filtered_data):
    if not filtered_data:
        return go.Figure().add_annotation(text="No data available", xref="paper", yref="paper")
    
    df = pd.DataFrame(filtered_data)
    return create_income_vs_sales_scatter(df)

# Callback to update product performance chart
@app.callback(
    Output('product-performance-chart', 'figure'),
    Input('filtered-data-store', 'data')
)
def update_product_performance_chart(filtered_data):
    if not filtered_data:
        return go.Figure().add_annotation(text="No data available", xref="paper", yref="paper")
    
    df = pd.DataFrame(filtered_data)
    return create_product_performance_chart(df)

# Callback to update heatmap chart
@app.callback(
    Output('heatmap-chart', 'figure'),
    Input('filtered-data-store', 'data')
)
def update_heatmap_chart(filtered_data):
    if not filtered_data:
        return go.Figure().add_annotation(text="No data available", xref="paper", yref="paper")
    
    df = pd.DataFrame(filtered_data)
    return create_heatmap_chart(df)

# Callback for export chart functionality
@app.callback(
    Output('download-chart', 'data'),
    Input('export-chart-button', 'n_clicks'),
    State('sales-trend-chart', 'figure'),
    prevent_initial_call=True
)
def export_chart(n_clicks, figure_data):
    if n_clicks and figure_data:
        # Convert figure to image
        fig = go.Figure(figure_data)
        img_bytes = fig.to_image(format="png")
        return dcc.send_bytes(img_bytes, "chart.png")
    return None

# Callback for export data functionality
@app.callback(
    Output('download-data', 'data'),
    Input('export-data-button', 'n_clicks'),
    State('filtered-data-store', 'data'),
    prevent_initial_call=True
)
def export_data(n_clicks, filtered_data):
    if n_clicks and filtered_data:
        df = pd.DataFrame(filtered_data)
        return dcc.send_data_frame(df.to_csv, "dashboard_data.csv")
    return None

# Add some custom CSS for better styling
app.index_string = '''
<!DOCTYPE html>
<html>
    <head>
        {%metas%}
        <title>Interactive Data Visualization Dashboard</title>
        {%favicon%}
        {%css%}
        <style>
            .dash-graph {
                height: 400px;
            }
            .card {
                box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
                border: none;
                border-radius: 10px;
            }
            .card-header {
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                border-radius: 10px 10px 0 0 !important;
                font-weight: bold;
            }
            .btn {
                border-radius: 8px;
                font-weight: 500;
            }
            .dropdown-container {
                margin-bottom: 15px;
            }
        </style>
    </head>
    <body>
        {%app_entry%}
        <footer>
            {%config%}
            {%scripts%}
            {%renderer%}
        </footer>
    </body>
</html>
'''

if __name__ == '__main__':
    print("🚀 Starting Interactive Data Visualization Dashboard...")
    print("📊 Dashboard will be available at: http://localhost:8050")
    print("📁 Data sources loaded:")
    print("   - Sales data: data/sales_data.csv")
    print("   - Customer data: data/customer_data.csv")
    print("   - Market data: API simulation")
    print("\n✨ Features available:")
    print("   - Interactive filters and date ranges")
    print("   - Multiple chart types and visualizations")
    print("   - Real-time data filtering")
    print("   - Export functionality")
    print("   - Responsive design")
    
    app.run_server(debug=True, host='0.0.0.0', port=8050)
