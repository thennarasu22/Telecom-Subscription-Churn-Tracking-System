
import streamlit as st
import pandas as pd
import plotly.express as px
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

st.set_page_config(
    page_title="Telecom Analytics Dashboard",
    layout="wide"
)

COLORS = [
    "#2563EB", "#10B981", "#F59E0B",
    "#EF4444", "#8B5CF6", "#06B6D4"
]

st.markdown("""
<style>
.stApp {
    background-color: #F3F6FB;
}
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}
h1 {
    color: #172554 !important;
    font-weight: 800 !important;
}
h2, h3 {
    color: #1E293B !important;
    font-weight: 700 !important;
}
[data-testid="stMetric"] {
    background: white;
    padding: 20px;
    border-radius: 14px;
    border: 1px solid #E2E8F0;
    box-shadow: 0 3px 12px rgba(15,23,42,0.05);
}
[data-testid="stMetricLabel"] {
    color: #64748B !important;
    font-weight: 600;
}
[data-testid="stMetricValue"] {
    color: #172554 !important;
    font-weight: 800;
}
div[data-testid="stPlotlyChart"] {
    background: white;
    padding: 12px;
    border-radius: 14px;
    border: 1px solid #E2E8F0;
}
[data-testid="stSidebar"] {
    background-color: white;
}
hr {
    border-color: #E2E8F0;
}
</style>
""", unsafe_allow_html=True)

st.title("Telecom Analytics Dashboard")
st.caption("Customer Churn | Revenue | Subscription | Business Insights")
st.markdown("---")

st.sidebar.title("Telecom Analytics")
st.sidebar.markdown("---")

password = st.sidebar.text_input(
    "MySQL Password",
    type="password"
)

st.sidebar.markdown("---")
st.sidebar.subheader("Dashboard Display")

display_mode = st.sidebar.radio(
    "Choose View",
    ["Full Dashboard", "Single Section"]
)

sections = [
    "Business Overview",
    "Monthly Revenue Trend",
    "Monthly Churn Trend",
    "Subscription Status",
    "Cancellation Reasons",
    "Regional Churn",
    "Payment Analysis",
    "Revenue by Plan",
    "Churn by Plan",
    "Support Tickets"
]

selected_section = None

if display_mode == "Full Dashboard":
    st.sidebar.markdown("---")
    st.sidebar.subheader("Jump to Section")

    anchor_ids = [
        "business-overview",
        "monthly-revenue-trend",
        "monthly-churn-trend",
        "subscription-status",
        "cancellation-reasons",
        "regional-churn",
        "payment-analysis",
        "revenue-by-plan",
        "churn-by-plan",
        "support-tickets"
    ]

    for section, anchor in zip(sections, anchor_ids):
        st.sidebar.markdown(f"[{section}](#{anchor})")

else:
    st.sidebar.markdown("---")
    st.sidebar.subheader("Select Section")

    selected_section = st.sidebar.selectbox(
        "Navigate to",
        sections
    )

st.sidebar.markdown("---")
st.sidebar.caption("Python | MySQL | Streamlit | Plotly")

if not password:
    st.info("Enter your MySQL password in the sidebar to connect.")
    st.stop()

try:
    engine = create_engine(
        URL.create(
            "mysql+pymysql",
            username="root",
            password=password,
            host="localhost",
            port=3306,
            database="project"
        )
    )

    with engine.connect() as connection:

        total_customers = connection.execute(
            text("SELECT COUNT(*) FROM customers")
        ).scalar()

        churned_customers = connection.execute(
            text("""
                SELECT COUNT(DISTINCT customer_id)
                FROM subscriptions
                WHERE status = 'Churned'
            """)
        ).scalar()

        total_revenue = connection.execute(
            text("""
                SELECT COALESCE(SUM(total_amount), 0)
                FROM invoices
            """)
        ).scalar()

        monthly_revenue = pd.read_sql(
            text("""
                SELECT
                    DATE_FORMAT(invoice_date, '%Y-%m') AS month,
                    SUM(total_amount) AS revenue
                FROM invoices
                GROUP BY month
                ORDER BY month
            """),
            connection
        )

        monthly_churn = pd.read_sql(
            text("""
                SELECT
                    DATE_FORMAT(churn_date, '%Y-%m') AS month,
                    COUNT(DISTINCT customer_id) AS churned_customers
                FROM churn_events
                GROUP BY month
                ORDER BY month
            """),
            connection
        )

        subscription_status = pd.read_sql(
            text("""
                SELECT status, COUNT(*) AS total
                FROM subscriptions
                GROUP BY status
            """),
            connection
        )

        cancellation_reasons = pd.read_sql(
            text("""
                SELECT cr.reason_text, COUNT(*) AS total
                FROM churn_events ce
                JOIN cancellation_reasons cr
                    ON ce.reason_id = cr.reason_id
                GROUP BY cr.reason_text
                ORDER BY total DESC
                LIMIT 10
            """),
            connection
        )

        regional_churn = pd.read_sql(
            text("""
                SELECT
                    r.zone,
                    COUNT(DISTINCT c.customer_id) AS total_customers,
                    COUNT(DISTINCT CASE
                        WHEN s.status = 'Churned'
                        THEN c.customer_id
                    END) AS churned_customers,
                    ROUND(
                        COUNT(DISTINCT CASE
                            WHEN s.status = 'Churned'
                            THEN c.customer_id
                        END) * 100.0 /
                        COUNT(DISTINCT c.customer_id), 2
                    ) AS churn_rate
                FROM customers c
                JOIN customer_addresses ca
                    ON c.customer_id = ca.customer_id
                    AND ca.is_primary = 1
                JOIN regions r
                    ON ca.region_id = r.region_id
                LEFT JOIN subscriptions s
                    ON c.customer_id = s.customer_id
                GROUP BY r.zone
                ORDER BY churn_rate DESC
            """),
            connection
        )

        payment_analysis = pd.read_sql(
            text("""
                SELECT
                    pm.method_name,
                    COUNT(p.payment_id) AS total_payments,
                    SUM(p.amount) AS total_amount
                FROM payments p
                JOIN payment_methods pm
                    ON p.method_id = pm.method_id
                GROUP BY pm.method_name
                ORDER BY total_payments DESC
            """),
            connection
        )

        revenue_by_plan = pd.read_sql(
            text("""
                SELECT
                    p.plan_name,
                    SUM(i.total_amount) AS revenue
                FROM invoices i
                JOIN subscriptions s
                    ON i.subscription_id = s.subscription_id
                JOIN plans p
                    ON s.plan_id = p.plan_id
                GROUP BY p.plan_id, p.plan_name
                ORDER BY revenue DESC
            """),
            connection
        )

        churn_by_plan = pd.read_sql(
            text("""
                SELECT
                    p.plan_name,
                    COUNT(DISTINCT s.customer_id) AS total_customers,
                    COUNT(DISTINCT CASE
                        WHEN s.status = 'Churned'
                        THEN s.customer_id
                    END) AS churned_customers,
                    ROUND(
                        COUNT(DISTINCT CASE
                            WHEN s.status = 'Churned'
                            THEN s.customer_id
                        END) * 100.0 /
                        COUNT(DISTINCT s.customer_id), 2
                    ) AS churn_rate
                FROM subscriptions s
                JOIN plans p
                    ON s.plan_id = p.plan_id
                GROUP BY p.plan_id, p.plan_name
                ORDER BY churn_rate DESC
            """),
            connection
        )

        support_analysis = pd.read_sql(
            text("""
                SELECT
                    status,
                    COUNT(*) AS total_tickets,
                    ROUND(AVG(satisfaction_score), 2) AS avg_satisfaction
                FROM support_tickets
                GROUP BY status
                ORDER BY total_tickets DESC
            """),
            connection
        )

    churn_rate = (
        churned_customers / total_customers * 100
        if total_customers else 0
    )

    st.sidebar.success("MySQL Connected Successfully")

    def show_line(data, x, y, color, labels=None):
        fig = px.line(
            data,
            x=x,
            y=y,
            markers=True,
            color_discrete_sequence=[color],
            labels=labels
        )

        fig.update_traces(
            line=dict(width=4),
            marker=dict(size=10)
        )

        fig.update_layout(
            template="plotly_white",
            margin=dict(l=20, r=20, t=30, b=20)
        )

        st.plotly_chart(fig, use_container_width=True)

    def show_bar(
        data, x, y,
        color=None,
        palette=None,
        orientation="v",
        scale=None,
        text=".2s",
        labels=None
    ):
        fig = px.bar(
            data,
            x=x,
            y=y,
            color=color,
            color_discrete_sequence=palette or COLORS,
            color_continuous_scale=scale,
            orientation=orientation,
            text_auto=text,
            labels=labels
        )

        fig.update_layout(
            template="plotly_white",
            margin=dict(l=20, r=20, t=30, b=20)
        )

        if scale:
            fig.update_layout(coloraxis_showscale=False)

        if color and not scale:
            fig.update_layout(showlegend=False)

        st.plotly_chart(fig, use_container_width=True)

    def show_section(section_name):
        return (
            display_mode == "Full Dashboard"
            or selected_section == section_name
        )

    if show_section("Business Overview"):
        st.markdown(
            '<div id="business-overview"></div>',
            unsafe_allow_html=True
        )

        st.header("1. Business Overview")
        st.caption("Key Business Performance Indicators")

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Total Customers", f"{total_customers:,}")
        col2.metric("Churned Customers", f"{churned_customers:,}")
        col3.metric("Churn Rate", f"{churn_rate:.2f}%")
        col4.metric("Total Revenue", f"₹{total_revenue:,.2f}")

        st.divider()

    if show_section("Monthly Revenue Trend"):
        st.markdown(
            '<div id="monthly-revenue-trend"></div>',
            unsafe_allow_html=True
        )

        st.header("2. Monthly Revenue Trend")

        show_line(
            monthly_revenue,
            "month",
            "revenue",
            "#2563EB",
            {
                "month": "Month",
                "revenue": "Revenue (₹)"
            }
        )

        st.divider()

    if show_section("Monthly Churn Trend"):
        st.markdown(
            '<div id="monthly-churn-trend"></div>',
            unsafe_allow_html=True
        )

        st.header("3. Monthly Churn Trend")

        show_line(
            monthly_churn,
            "month",
            "churned_customers",
            "#EF4444",
            {
                "month": "Month",
                "churned_customers": "Churned Customers"
            }
        )

        st.divider()

    if show_section("Subscription Status"):
        st.markdown(
            '<div id="subscription-status"></div>',
            unsafe_allow_html=True
        )

        st.header("4. Subscription Status Breakdown")

        show_bar(
            subscription_status,
            "status",
            "total",
            color="status",
            text=True,
            labels={
                "status": "Subscription Status",
                "total": "Total Subscriptions"
            }
        )

        st.divider()

    if show_section("Cancellation Reasons"):
        st.markdown(
            '<div id="cancellation-reasons"></div>',
            unsafe_allow_html=True
        )

        st.header("5. Top 10 Cancellation Reasons")

        sorted_reasons = cancellation_reasons.sort_values("total")

        show_bar(
            sorted_reasons,
            "total",
            "reason_text",
            color="total",
            orientation="h",
            scale="Oranges",
            text=True,
            labels={
                "total": "Number of Cancellations",
                "reason_text": "Cancellation Reason"
            }
        )

        st.divider()

    if show_section("Regional Churn"):
        st.markdown(
            '<div id="regional-churn"></div>',
            unsafe_allow_html=True
        )

        st.header("6. Churn Rate by Region")

        show_bar(
            regional_churn,
            "zone",
            "churn_rate",
            color="churn_rate",
            scale="Reds",
            text=".2f",
            labels={
                "zone": "Region",
                "churn_rate": "Churn Rate (%)"
            }
        )

        st.divider()

    if show_section("Payment Analysis"):
        st.markdown(
            '<div id="payment-analysis"></div>',
            unsafe_allow_html=True
        )

        st.header("7. Payment Method Analysis")

        show_bar(
            payment_analysis,
            "method_name",
            "total_payments",
            color="method_name",
            text=True,
            labels={
                "method_name": "Payment Method",
                "total_payments": "Total Payments"
            }
        )

        st.divider()

    if show_section("Revenue by Plan"):
        st.markdown(
            '<div id="revenue-by-plan"></div>',
            unsafe_allow_html=True
        )

        st.header("8. Revenue by Plan")

        show_bar(
            revenue_by_plan,
            "plan_name",
            "revenue",
            color="plan_name",
            text=".2s",
            labels={
                "plan_name": "Plan",
                "revenue": "Revenue (₹)"
            }
        )

        st.divider()

    if show_section("Churn by Plan"):
        st.markdown(
            '<div id="churn-by-plan"></div>',
            unsafe_allow_html=True
        )

        st.header("9. Churn Rate by Plan")

        show_bar(
            churn_by_plan,
            "plan_name",
            "churn_rate",
            color="churn_rate",
            scale="Purples",
            text=".2f",
            labels={
                "plan_name": "Plan",
                "churn_rate": "Churn Rate (%)"
            }
        )

        st.divider()

    if show_section("Support Tickets"):
        st.markdown(
            '<div id="support-tickets"></div>',
            unsafe_allow_html=True
        )

        st.header("10. Support Ticket Analysis")

        show_bar(
            support_analysis,
            "status",
            "total_tickets",
            color="status",
            text=True,
            labels={
                "status": "Ticket Status",
                "total_tickets": "Total Tickets"
            }
        )

        st.subheader("Support Ticket Details")

        st.dataframe(
            support_analysis,
            hide_index=True,
            use_container_width=True
        )

    st.markdown("---")

    st.caption(
        "Telecom Subscription & Churn Tracking System | "
        "Python | MySQL | Pandas | Streamlit | Plotly"
    )

except Exception as e:
    st.error(f"Database connection failed: {e}")
