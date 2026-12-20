# Telecom Subscription & Churn Tracking System

**🔗 Live Demo:** [Open Dashboard](https://telecom-subscription-churn-tracking-system-zsnzbdpmvna8vsecvqz.streamlit.app/)

## Project Overview

This project is a telecom-style subscription management and customer churn analytics system developed using MySQL and Python.

The system contains a relational database with 20 interconnected tables covering customers, regions, subscription plans, add-ons, usage records, invoices, payments, support tickets, customer feedback, marketing campaigns and churn events.

It also includes a Python-based interactive analytics dashboard built with Streamlit and Plotly. The dashboard connects directly to the MySQL database and presents key business metrics, revenue trends, subscription performance and customer churn insights.

An Entity Relationship (ER) diagram is included to illustrate the database structure and relationships.

## Project Objectives

- Design a normalized relational database for a subscription-based business.
- Implement primary keys, foreign keys and many-to-many relationships.
- Write SQL queries using joins, subqueries and aggregate functions.
- Connect Python with MySQL using SQLAlchemy and PyMySQL.
- Retrieve and analyze data using Pandas.
- Build an interactive dashboard using Streamlit and Plotly.
- Analyze customer churn, revenue and subscription performance.

## Database Structure

The database contains 20 relational tables:

| # | Table | Purpose |
|---|---|---|
| 1 | regions | City, state and zone details |
| 2 | marketing_campaigns | Campaign details and budget |
| 3 | plans | Subscription plans and pricing |
| 4 | addons | Add-on services and pricing |
| 5 | discounts | Discount codes and validity |
| 6 | payment_methods | Payment method details |
| 7 | ticket_categories | Support ticket categories |
| 8 | cancellation_reasons | Cancellation reasons |
| 9 | support_agents | Support agent details |
| 10 | customers | Customer information |
| 11 | customer_addresses | Customer addresses linked to regions |
| 12 | subscriptions | Customer subscription details |
| 13 | subscription_addons | Subscription and add-on mapping |
| 14 | usage_logs | Monthly usage information |
| 15 | invoices | Customer billing details |
| 16 | invoice_items | Invoice line items |
| 17 | payments | Payment transactions |
| 18 | support_tickets | Customer support tickets |
| 19 | nps_feedback | Customer satisfaction feedback |
| 20 | churn_events | Customer churn records |

## Key Relationships

The database uses primary keys and foreign keys to maintain relationships between tables.

- marketing_campaigns → customers
- customers → customer_addresses
- regions → customer_addresses
- customers → subscriptions
- plans → subscriptions
- subscriptions → subscription_addons
- addons → subscription_addons
- subscriptions → usage_logs
- subscriptions → invoices
- discounts → invoices
- invoices → invoice_items
- invoices → payments
- payment_methods → payments
- customers → support_tickets
- ticket_categories → support_tickets
- support_agents → support_tickets
- customers → nps_feedback
- subscriptions → churn_events
- customers → churn_events
- cancellation_reasons → churn_events

The many-to-many relationship between subscriptions and add-ons is handled through the `subscription_addons` junction table.

## Entity Relationship Diagram

The ER diagram illustrates the database tables, primary keys, foreign keys and relationships.

![Entity Relationship Diagram](ER_Diagram.png)

## Technologies Used

| Category | Technologies |
|---|---|
| Database | MySQL |
| Query Language | SQL |
| Programming Language | Python |
| Data Analysis | Pandas, NumPy |
| Database Connectivity | SQLAlchemy, PyMySQL |
| Dashboard | Streamlit |
| Interactive Charts | Plotly |
| Data Visualization | Matplotlib, Seaborn |
| Development Tools | Jupyter Notebook, MySQL Workbench |
| Version Control | Git, GitHub |

## Dataset

- 20 relational tables
- 5,000 records per table
- 100,000 records in total

The dataset is synthetic and generated for learning and analytical practice. It does not contain real customer information.

## SQL Concepts Practiced

- SELECT, WHERE, DISTINCT, ORDER BY
- GROUP BY and HAVING
- Aggregate functions: COUNT(), SUM(), AVG(), MIN(), MAX()
- INNER JOIN and LEFT JOIN
- Multiple-table joins
- Subqueries
- CASE statements
- Date-based analysis

The project includes 73 SQL analytical queries covering different business scenarios.

## Python Integration

The `churn_analysis.ipynb` notebook connects Python to MySQL using SQLAlchemy and PyMySQL.

Pandas is used to retrieve, process and analyze data, while Matplotlib and Seaborn are used for visualization.

### Analysis Performed

- Overall subscription churn analysis
- Churn by contract type and plan tier
- Cancellation reason analysis
- Churn by geographical zone
- Monthly revenue analysis

## Interactive Streamlit Dashboard

The project includes an interactive dashboard that connects directly to the MySQL database.

### Dashboard Design Preview

The following image represents the dashboard UI design concept. It is a visual preview and not a screenshot of the running application.

![Dashboard Design Preview](dashboard-preview.png)

### Dashboard Features

1. **Business Overview** – Total customers, churned customers, churn rate and total revenue.
2. **Monthly Revenue Trend** – Monthly revenue analysis.
3. **Monthly Churn Trend** – Monthly customer churn analysis.
4. **Subscription Status** – Active, churned and switched subscriptions.
5. **Top 10 Cancellation Reasons** – Most common cancellation reasons.
6. **Churn Rate by Region** – Regional churn comparison.
7. **Payment Method Analysis** – Payment count and amount by payment method.
8. **Revenue by Plan** – Revenue generated by each subscription plan.
9. **Churn Rate by Plan** – Churn comparison across subscription plans.
10. **Support Ticket Analysis** – Support ticket status and satisfaction analysis.

### Dashboard Navigation

- **Full Dashboard** – Displays all dashboard sections on one page with sidebar navigation.
- **Single Section** – Displays one selected dashboard section at a time.

### Dashboard Technologies

Python, Streamlit, Pandas, Plotly, SQLAlchemy, PyMySQL and MySQL.

## Repository Structure

```text
Telecom-Subscription-Churn-Tracking-System/
│
├── README.md
├── requirements.txt
├── 01_create_tables.sql
├── 02_insert_data.sql
├── 03_queries.sql
├── ER_Diagram.png
├── dashboard-preview.png
├── churn_analysis.ipynb
└── app.py
```

## How to Run the Project

### 1. Clone the Repository

```bash
git clone https://github.com/thennarasu22/Telecom-Subscription-Churn-Tracking-System.git
```

Navigate to the project directory:

```bash
cd Telecom-Subscription-Churn-Tracking-System
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Database Setup

1. Open MySQL Workbench.
2. Run `01_create_tables.sql` to create the database and tables.
3. Run `02_insert_data.sql` to insert the dataset.
4. Run `03_queries.sql` to execute the analytical queries.

### 4. Python Notebook

Start Jupyter Notebook:

```bash
python -m notebook
```

Open `churn_analysis.ipynb`, configure your MySQL connection details and execute the notebook cells.

### 5. Streamlit Dashboard

Run the application from the project directory:

```bash
python -m streamlit run app.py
```

Open the local URL displayed in the terminal.

Enter your MySQL password in the dashboard sidebar to establish the database connection.

## Project Outcomes

- Designed a relational database with 20 interconnected tables.
- Created and loaded 100,000 synthetic records.
- Practiced 73 SQL analytical queries.
- Connected MySQL with Python using SQLAlchemy and PyMySQL.
- Performed customer churn and revenue analysis.
- Developed an interactive dashboard with 10 analytical sections.
- Presented business insights through interactive visualizations.

## Note

This project uses synthetic data and is intended for educational, analytical and portfolio purposes only.

The dashboard preview image represents the UI design concept and is not a live dashboard screenshot.

## Author

**Thennarasu R**

Database Design | SQL Analytics | Python | Streamlit Dashboard
