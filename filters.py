import dash_bootstrap_components as dbc
from dash import html, dcc
from typing import List, Dict
from utils.helpers import get_date_range_options

def create_date_range_filter():
    """Create date range filter component"""
    return dbc.Card([
        dbc.CardHeader("Date Range Filter"),
        dbc.CardBody([
            dcc.Dropdown(
                id='date-range-dropdown',
                options=get_date_range_options(),
                value='30d',
                clearable=False,
                style={'marginBottom': '10px'}
            ),
            html.Div([
                dcc.DatePickerRange(
                    id='date-picker-range',
                    start_date_placeholder_text="Start Date",
                    end_date_placeholder_text="End Date",
                    calendar_orientation='horizontal',
                    style={'display': 'none'}
                )
            ], id='custom-date-container')
        ])
    ], className="mb-3")

def create_category_filter(categories: List[str]):
    """Create category filter component"""
    return dbc.Card([
        dbc.CardHeader("Category Filter"),
        dbc.CardBody([
            dcc.Dropdown(
                id='category-filter',
                options=[{'label': 'All Categories', 'value': 'all'}] + 
                        [{'label': cat, 'value': cat} for cat in categories],
                value='all',
                clearable=False
            )
        ])
    ], className="mb-3")

def create_region_filter(regions: List[str]):
    """Create region filter component"""
    return dbc.Card([
        dbc.CardHeader("Region Filter"),
        dbc.CardBody([
            dcc.Dropdown(
                id='region-filter',
                options=[{'label': 'All Regions', 'value': 'all'}] + 
                        [{'label': region, 'value': region} for region in regions],
                value='all',
                clearable=False
            )
        ])
    ], className="mb-3")

def create_income_filter():
    """Create income level filter component"""
    return dbc.Card([
        dbc.CardHeader("Income Level Filter"),
        dbc.CardBody([
            dcc.Dropdown(
                id='income-filter',
                options=[
                    {'label': 'All Income Levels', 'value': 'all'},
                    {'label': 'Low Income', 'value': 'Low'},
                    {'label': 'Medium Income', 'value': 'Medium'},
                    {'label': 'High Income', 'value': 'High'}
                ],
                value='all',
                clearable=False
            )
        ])
    ], className="mb-3")

def create_chart_type_filter():
    """Create chart type selector"""
    return dbc.Card([
        dbc.CardHeader("Chart Type"),
        dbc.CardBody([
            dcc.Dropdown(
                id='chart-type-selector',
                options=[
                    {'label': 'Line Chart', 'value': 'line'},
                    {'label': 'Bar Chart', 'value': 'bar'},
                    {'label': 'Scatter Plot', 'value': 'scatter'},
                    {'label': 'Heatmap', 'value': 'heatmap'}
                ],
                value='line',
                clearable=False
            )
        ])
    ], className="mb-3")

def create_refresh_button():
    """Create refresh data button"""
    return dbc.Card([
        dbc.CardBody([
            dbc.Button(
                "🔄 Refresh Data",
                id="refresh-button",
                color="primary",
                className="w-100",
                n_clicks=0
            )
        ])
    ], className="mb-3")

def create_export_controls():
    """Create export controls"""
    return dbc.Card([
        dbc.CardHeader("Export Options"),
        dbc.CardBody([
            dbc.Row([
                dbc.Col([
                    dbc.Button(
                        "📊 Export Chart",
                        id="export-chart-button",
                        color="success",
                        className="w-100 mb-2"
                    )
                ], width=6),
                dbc.Col([
                    dbc.Button(
                        "📄 Export Data",
                        id="export-data-button",
                        color="info",
                        className="w-100 mb-2"
                    )
                ], width=6)
            ]),
            dcc.Download(id="download-chart"),
            dcc.Download(id="download-data")
        ])
    ], className="mb-3")

def create_summary_cards():
    """Create summary cards for KPIs"""
    return dbc.Row([
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H4("💰", className="text-center mb-2"),
                    html.H5(id="total-revenue", className="text-center text-success"),
                    html.P("Total Revenue", className="text-center text-muted mb-0")
                ])
            ], className="text-center")
        ], width=3),
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H4("📦", className="text-center mb-2"),
                    html.H5(id="total-orders", className="text-center text-primary"),
                    html.P("Total Orders", className="text-center text-muted mb-0")
                ])
            ], className="text-center")
        ], width=3),
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H4("📊", className="text-center mb-2"),
                    html.H5(id="avg-order-value", className="text-center text-info"),
                    html.P("Avg Order Value", className="text-center text-muted mb-0")
                ])
            ], className="text-center")
        ], width=3),
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H4("👥", className="text-center mb-2"),
                    html.H5(id="unique-customers", className="text-center text-warning"),
                    html.P("Unique Customers", className="text-center text-muted mb-0")
                ])
            ], className="text-center")
        ], width=3)
    ], className="mb-4")

def create_filter_sidebar(categories: List[str], regions: List[str]):
    """Create complete filter sidebar"""
    return dbc.Col([
        html.H4("📊 Dashboard Filters", className="mb-3"),
        create_date_range_filter(),
        create_category_filter(categories),
        create_region_filter(regions),
        create_income_filter(),
        create_chart_type_filter(),
        create_refresh_button(),
        create_export_controls()
    ], width=3, className="pr-3")

def create_main_content_area():
    """Create main content area for charts"""
    return dbc.Col([
        create_summary_cards(),
        dbc.Row([
            dbc.Col([
                dbc.Card([
                    dbc.CardHeader("Sales Trend Analysis"),
                    dbc.CardBody([
                        dcc.Graph(id="sales-trend-chart")
                    ])
                ])
            ], width=12)
        ], className="mb-4"),
        dbc.Row([
            dbc.Col([
                dbc.Card([
                    dbc.CardHeader("Category Distribution"),
                    dbc.CardBody([
                        dcc.Graph(id="category-pie-chart")
                    ])
                ])
            ], width=6),
            dbc.Col([
                dbc.Card([
                    dbc.CardHeader("Regional Performance"),
                    dbc.CardBody([
                        dcc.Graph(id="region-bar-chart")
                    ])
                ])
            ], width=6)
        ], className="mb-4"),
        dbc.Row([
            dbc.Col([
                dbc.Card([
                    dbc.CardHeader("Customer Demographics"),
                    dbc.CardBody([
                        dcc.Graph(id="demographics-chart")
                    ])
                ])
            ], width=6),
            dbc.Col([
                dbc.Card([
                    dbc.CardHeader("Income vs Sales Analysis"),
                    dbc.CardBody([
                        dcc.Graph(id="income-sales-scatter")
                    ])
                ])
            ], width=6)
        ], className="mb-4"),
        dbc.Row([
            dbc.Col([
                dbc.Card([
                    dbc.CardHeader("Product Performance"),
                    dbc.CardBody([
                        dcc.Graph(id="product-performance-chart")
                    ])
                ])
            ], width=12)
        ], className="mb-4"),
        dbc.Row([
            dbc.Col([
                dbc.Card([
                    dbc.CardHeader("Sales Heatmap"),
                    dbc.CardBody([
                        dcc.Graph(id="heatmap-chart")
                    ])
                ])
            ], width=12)
        ])
    ], width=9)
