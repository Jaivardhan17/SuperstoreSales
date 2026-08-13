# 📊 Superstore Sales Analytics Dashboard

A professional, multi-layer data analytics project demonstrating Python, SQL, and Excel skills through analysis of global superstore sales data (500K+ orders).

## 🎯 Project Overview

This project showcases end-to-end data engineering and analytics:
- **Data Engineering**: CSV ingestion, cleaning, validation, and SQLite persistence
- **SQL Analytics**: Complex queries with window functions, aggregations, and indexing
- **Multi-format Reporting**: Excel dashboards, PNG charts, CLI output, and interactive Streamlit web app
- **Professional Architecture**: Modular code with separation of concerns (data → analysis → reporting)

## 📊 What You'll Learn

This project demonstrates:
- Handling messy real-world data (mixed date formats, currency symbols, missing values)
- Building ETL pipelines (Extract → Transform → Load)
- Writing efficient SQL queries with window functions
- Object-oriented Python design patterns
- Multi-format output generation (Excel, PNG, CSV, JSON)
- Professional project structure for production code

## 📁 Project Structure

```
superstore-sales-dashboard/
├── README.md                          # Project documentation
├── requirements.txt                   # Python dependencies
├── app.py                             # Streamlit interactive dashboard
├── SuperStoreOrders.csv               # Raw data (500K+ orders)
└── .gitignore                         # Git ignore file
```

## 🚀 Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the Complete Pipeline
```bash
# Setup: Load CSV and create SQLite database
python main.py --setup

# Analyze: Run SQL queries and print results
python main.py --analyze

# Generate Reports: Create Excel dashboards
python main.py --generate-excel

# Generate Charts: Create PNG visualizations
python main.py --charts

# Run Everything
python main.py --all
```

### 3. Launch Interactive Dashboard
```bash
streamlit run app.py
```

Streamlit dashboard will open at `http://localhost:8501`

## 🎯 Features

### CLI Pipeline (`main.py`)

| Command | Purpose | Output |
|---|---|---|
| `--setup` | Load CSV, clean, validate, create SQLite DB | superstore.db |
| `--analyze` | Run SQL queries and print analytics | Console output |
| `--generate-excel` | Create formatted Excel dashboards | output/*.xlsx |
| `--charts` | Generate static PNG charts | output/reports/*.png |
| `--all` | Run complete pipeline | All above |

### Interactive Dashboard (`app.py`)

**Real-time metrics:**
- Total sales, profit, and profit margin
- Order volume and customer count
- YoY growth rates

**Visualizations:**
- Sales & profit trends over time
- Revenue by region and category
- Profitability analysis by product
- Discount impact analysis
- Regional performance comparison
- Customer segment distribution

**Interactive Features:**
- Date range filtering
- Multi-select filters (region, category, segment)
- Hover tooltips with detailed data
- Drill-down capabilities

### SQL Analytics

Advanced queries demonstrating:
- Window functions (LAG, ROW_NUMBER, RANK)
- Complex aggregations
- Month-over-month growth calculations
- Cohort analysis
- RFM segmentation

## 📈 Sample Outputs

### Excel Dashboard
- Executive summary with KPIs
- Monthly trending analysis
- Profitability by category
- Regional performance
- Customer segmentation
- Formatted charts and tables

### Streamlit App
- Real-time interactive filters
- 6+ different chart types
- Detailed data tables
- Summary statistics sidebar

## 🛠️ Technologies Used

| Technology | Purpose | Why |
|---|---|---|
| **Python 3.10+** | Core language | Modern type hints, performance |
| **Pandas** | Data manipulation | 500K rows, column operations |
| **SQLite** | Persistent database | Single-file, zero setup, indexed queries |
| **SQL** | Analytics queries | Window functions, performance, reusability |
| **Openpyxl** | Excel generation | Formatting, formulas, professional reports |
| **Matplotlib/Seaborn** | Static charts | High-quality PNG exports |
| **Plotly** | Interactive dashboards | Modern web viz, hover/zoom |
| **Streamlit** | Web framework | Minimal code, maximum interactivity |

## 💡 Architecture Highlights

### 1. Data Pipeline
```
CSV → DataLoader (clean & validate) → SQLite (with indexes)
```
- Handles multiple date formats
- Cleans currency values (removes commas, dollar signs)
- Fills missing values intelligently
- Creates indexes for fast queries

### 2. Analysis Layer
```
SQLite (via SQL queries) → DataAnalyzer → Pandas DataFrames
```
- Separates data concerns (analysis doesn't touch raw CSV)
- Reusable SQL queries
- Scalable to PostgreSQL/MySQL

### 3. Multi-Format Output
```
DataFrames → {Excel, PNG, Console, JSON, Streamlit}
```
- Same data, different formats for different audiences
- Executives get Excel, data scientists get CSV, stakeholders get web dashboard

## 📚 Skills Demonstrated

✅ **Data Engineering**
- ETL pipeline design
- Data validation and cleaning
- Database indexing for performance

✅ **SQL & Databases**
- Complex query writing
- Window functions (LAG, ROW_NUMBER)
- Database schema design
- Query optimization

✅ **Python & OOP**
- Class-based architecture
- Separation of concerns
- Type hints and documentation
- Error handling

✅ **Reporting & Visualization**
- Excel formatting and automation
- Interactive web dashboards (Streamlit)
- Static charts (Matplotlib)
- Interactive charts (Plotly)

✅ **Professional Development**
- Modular code structure
- Configuration management
- CLI interface design
- Git-ready project layout

## 🔄 Workflow Examples

### For Analysts
```bash
# Generate latest Excel dashboard for stakeholders
python main.py --setup --generate-excel
```

### For Data Scientists
```bash
# Load data and run custom SQL analysis
python main.py --setup
# Then use SQLite with Python or direct SQL queries
```

### For Managers/Executives
```bash
# View latest metrics and trends
streamlit run app.py
# Export to Excel for presentations
python main.py --generate-excel
```

## 📊 Dataset

**SuperStoreOrders.csv** (500K+ records)
- Order-level granularity
- Fields: order_id, order_date, ship_date, customer_name, region, category, subcategory, sales, quantity, discount, profit, shipping_cost, ship_mode

## 🎓 Learning Outcomes

By studying this project, you'll learn:
1. How to structure a professional data analytics project
2. Best practices in Python for data engineering
3. SQL skills beyond basic SELECT statements
4. How to build data pipelines that scale
5. Multiple reporting formats for different audiences
6. Modern BI tool integration (Streamlit, Excel)

## 🚀 Next Steps / Enhancements

- [ ] Deploy Streamlit app to Streamlit Cloud or Heroku
- [ ] Migrate to PostgreSQL for production use
- [ ] Add Power BI integration
- [ ] Implement automated daily/weekly reporting
- [ ] Add real-time data ingestion
- [ ] Create unit tests for data pipeline
- [ ] Add Docker containerization

## 📄 License

This project is part of a professional data analytics portfolio
```

### 3. Run Analysis
```bash
python main.py --analyze
```

### 4. Set Up Database & Run SQL Analytics
```bash
# Create PostgreSQL database
psql -U postgres -f sql/create_schema.sql

# Load data and run analysis
psql -U postgres -d superstore -f sql/analysis_postgresql.sql
```

## 📊 Key Features

### Data Analysis
- **Executive KPIs**: Total sales, profit, margins, customer metrics
- **Trend Analysis**: Monthly sales/profit tracking with YoY growth
- **Market Analysis**: Performance by region, market, and category
- **Product Analysis**: Profitability analysis and loss leaders
- **Shipping Efficiency**: Cost analysis by shipping mode

### Excel Dashboard Includes
- **Summary Dashboard**: Key metrics and KPIs with formatting
- **Sales Trend Analysis**: Monthly sales and profit with sparklines
- **Product Performance**: Top/bottom products by profit
- **Market & Category Analysis**: Regional and category breakdowns
- **Customer Segmentation**: Revenue by customer segment
- **Discount Impact**: Analysis of discount effects on profit

### SQL Queries
- Clean data transformations
- Aggregate KPI calculations
- Time-series trend analysis
- Market/category profitability
- Shipping efficiency metrics
- Product performance rankings

## 📈 Data Insights

The dataset contains:
- **500K+** orders across multiple years
- **50K+** unique customers
- **3** product categories: Office Supplies, Furniture, Technology
- **Multiple** geographic markets and regions
- **4** shipping modes with cost analysis

## 🔍 Analysis Highlights

Key analyses performed:
1. **Profitability by Market**: Identify high/low performing markets
2. **Discount Impact**: Quantify effect of discounts on profit margins
3. **Shipping Costs**: Optimize shipping mode vs. delivery time
4. **Customer Segments**: Revenue distribution across Consumer, Corporate, Home Office
5. **Product Mix**: Identify best and worst performing products
6. **Temporal Trends**: Seasonal patterns and YoY growth

## 💼 Tools & Technologies

| Technology | Purpose | File |
|-----------|---------|------|
| **Python 3.8+** | Data processing, analysis, Excel generation | `src/` |
| **Pandas** | Data manipulation and analysis | `src/data_loader.py` |
| **NumPy** | Numerical computations | `src/analysis.py` |
| **Matplotlib/Seaborn** | Data visualization | `src/visualizations.py` |
| **OpenPyXL/XlsxWriter** | Excel workbook generation | `src/excel_generator.py` |
| **PostgreSQL** | Database storage and analysis | `sql/` |
| **SQL** | Advanced analytics queries | `sql/analysis_postgresql.sql` |

## 📝 Usage Examples

### Generate Dashboard
```python
from src.excel_generator import ExcelDashboard
dashboard = ExcelDashboard('SuperStoreOrders.csv')
dashboard.generate_all_sheets()
dashboard.save('output/SuperStore_Dashboard.xlsx')
```

### Run Analysis
```python
from src.analysis import DataAnalyzer
analyzer = DataAnalyzer('SuperStoreOrders.csv')
kpis = analyzer.get_executive_kpis()
trends = analyzer.get_monthly_trends()
```

### Load and Explore Data
```python
from src.data_loader import DataLoader
loader = DataLoader('SuperStoreOrders.csv')
df = loader.load_and_clean()
print(loader.get_data_summary())
```

## 🎓 Learning Outcomes

This project demonstrates:
- ✅ Data cleaning and validation in Python
- ✅ Statistical analysis and business metrics
- ✅ Professional Excel report generation with formatting
- ✅ SQL query optimization and database analytics
- ✅ Data visualization best practices
- ✅ Professional code structure and documentation
- ✅ Reproducible analysis workflows

## 📊 Performance Metrics

- **Processing Time**: Efficiently handles 500K+ records
- **Dashboard Generation**: Excel workbook created in seconds
- **SQL Queries**: Optimized for sub-second response times
- **Code Quality**: Well-documented with type hints and docstrings

## 🔐 Data Privacy

This dataset is synthetic superstore data suitable for portfolio projects. No personal information is exposed.

**Last Updated**: 2026-08-13
