# Interactive Data Visualization Dashboard

## Project Overview
This project creates an interactive data visualization dashboard using Python, Dash, and Plotly. The dashboard integrates multiple data sources and provides interactive features for data exploration and decision-making.

## Features
- **Multi-Source Data Integration**: Connects to CSV files, databases, and API endpoints
- **Interactive Visualizations**: Charts, graphs, and tables with hover effects and filtering
- **Real-time Data Updates**: Live data refresh capabilities
- **Responsive Design**: Works on desktop and mobile devices
- **Advanced Filtering**: Date ranges, categories, and custom filters
- **Export Functionality**: Download charts and data as images/CSV

## Data Sources
1. **Sales Data**: CSV file with sales transactions
2. **Customer Data**: Database connection for customer information
3. **Market Data**: API integration for real-time market metrics

## Installation

1. Clone the repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Set up environment variables (see `.env.example`)
4. Run the dashboard:
   ```bash
   python app.py
   ```

## Usage
- Open your browser and navigate to `http://localhost:8050`
- Use the filters to explore different data views
- Hover over charts for detailed information
- Download visualizations using the export buttons

## Project Structure
```
├── app.py                 # Main dashboard application
├── data/                  # Data files and sources
│   ├── sales_data.csv     # Sample sales data
│   └── customer_data.csv  # Sample customer data
├── components/            # Dashboard components
│   ├── charts.py         # Chart components
│   ├── filters.py        # Filter components
│   └── layout.py         # Layout components
├── utils/                 # Utility functions
│   ├── data_loader.py    # Data loading utilities
│   └── helpers.py        # Helper functions
└── assets/               # CSS and static files
```

## Technologies Used
- **Dash**: Web framework for building analytical web applications
- **Plotly**: Interactive plotting library
- **Pandas**: Data manipulation and analysis
- **SQLAlchemy**: Database ORM
- **Bootstrap**: Responsive UI components
