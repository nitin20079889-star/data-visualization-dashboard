import sys
import tkinter as tk
from tkinter import messagebox
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# =====================================================================
# DATA LAYER: MULTI-SOURCE SENSORY DATASETS (As per Goal #1)
# =====================================================================
# Source A: Core Transactional Metrics (E-commerce Operations Data)
sales_data = pd.DataFrame({
    'Region': ['North India', 'South India', 'East India', 'West India', 'North India', 'South India', 'East India', 'West India'],
    'Category': ['Electronics', 'Electronics', 'Accessories', 'Accessories', 'Clothing', 'Clothing', 'Electronics', 'Clothing'],
    'Revenue_INR': [250000, 410000, 85000, 120000, 175000, 210000, 310000, 190000],
    'Units_Sold': [120, 195, 450, 610, 340, 410, 150, 380]
})

# Source B: Digital Engagement Telemetry (Web Performance Logs)
traffic_data = pd.DataFrame({
    'Month': ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun'],
    'Web_Traffic': [15000, 18500, 22000, 21000, 26000, 31000],
    'Conversion_Rate_Pct': [2.1, 2.4, 2.5, 2.3, 2.8, 3.2]
})

# =====================================================================
# PROCESSING LAYER: ANALYTICS GENERATION MOTORS
# =====================================================================
def generate_regional_revenue_chart(selected_category):
    """Generates an interactive bar chart based on a selected product category."""
    # Applying interactive data filtering logic (Goal #2)
    filtered_df = sales_data[sales_data['Category'] == selected_category]
    
    if filtered_df.empty:
        messagebox.showwarning("Data Alert", f"No matrix records found for category: {selected_category}")
        return
        
    fig = px.bar(
        filtered_df, 
        x='Region', 
        y='Revenue_INR',
        color='Region',
        text_auto='.2s',
        title=f"Regional Revenue Overview - Category: {selected_category}",
        labels={'Revenue_INR': 'Gross Revenue (INR)'},
        template='plotly_dark'
    )
    fig.update_layout(title_font_size=18, showlegend=False)
    fig.show()

def generate_conversion_trend_chart():
    """Generates an advanced multi-axis line chart combining web traffic and conversion rates."""
    fig = go.Figure()

    # Primary Axis - Bar Chart for Total Traffic
    fig.add_trace(go.Bar(
        x=traffic_data['Month'],
        y=traffic_data['Web_Traffic'],
        name='Monthly Page Views',
        marker_color='rgb(55, 83, 109)'
    ))

    # Secondary Axis - Line Chart for Conversion Trends
    fig.add_trace(go.Scatter(
        x=traffic_data['Month'],
        y=traffic_data['Conversion_Rate_Pct'],
        name='Conversion Rate (%)',
        yaxis='y2',
        line=dict(color='rgb(26, 118, 255)', width=3)
    ))

    # Setting layout boundaries for double y-axes (Goal #3)
    fig.update_layout(
        title='Web Traffic Over Time vs. Sales Conversion Performance',
        xaxis=dict(title='Operational Months 2026'),
        yaxis=dict(title='Total Page Traffic Volume'),
        yaxis2=dict(
            title='Sales Conversion Success Ratio (%)',
            overlaying='y',
            side='right'
        ),
        template='plotly_dark',
        legend=dict(x=0.01, y=0.99)
    )
    fig.show()

# =====================================================================
# INTERFACE LAYER: GUI WINDOW SYSTEM CONTROL MATRIX
# =====================================================================
def initiate_dashboard_control_panel():
    # Setup master operating system interface window
    root = tk.Tk()
    root.title("Uptricks Analytics Engine Control Panel")
    root.geometry("450x320")
    root.configure(bg="#1e1e2e")
    
    # Title Section Layout
    title_label = tk.Label(
        root, 
        text="DATA VISUALIZATION CONTROL", 
        font=("Helvetica", 14, "bold"), 
        fg="#cdd6f4", 
        bg="#1e1e2e"
    )
    title_label.pack(pady=15)
    
    # Dropdown interactive filtering node wrapper
    filter_frame = tk.LabelFrame(root, text=" Dynamic Market Filters ", fg="#a6e3a1", bg="#1e1e2e", font=("Helvetica", 10))
    filter_frame.pack(pady=15, padx=20, fill="x")
    
    dropdown_label = tk.Label(filter_frame, text="Product Category Select:", fg="#cdd6f4", bg="#1e1e2e")
    dropdown_label.grid(row=0, column=0, padx=10, pady=10)
    
    category_variable = tk.StringVar(root)
    category_variable.set("Electronics") # Default selection option
    
    category_menu = tk.OptionMenu(filter_frame, category_variable, "Electronics", "Accessories", "Clothing")
    category_menu.config(bg="#313244", fg="#cdd6f4", activebackground="#45475a")
    category_menu.grid(row=0, column=1, padx=10, pady=10)
    
    # Execution Button Hooks
    btn_regional_sales = tk.Button(
        root, 
        text="📈 Render Interactive Sales Layout", 
        command=lambda: generate_regional_revenue_chart(category_variable.get()),
        bg="#89b4fa", fg="#11111b", font=("Helvetica", 10, "bold"),
        activebackground="#b4befe"
    )
    btn_regional_sales.pack(pady=10, padx=20, fill="x")
    
    btn_traffic_trends = tk.Button(
        root, 
        text="📊 Render Multi-Source Traffic Metrics", 
        command=generate_conversion_trend_chart,
        bg="#fab387", fg="#11111b", font=("Helvetica", 10, "bold"),
        activebackground="#f9e2af"
    )
    btn_traffic_trends.pack(pady=10, padx=20, fill="x")
    
    root.mainloop()

if __name__ == "__main__":
    initiate_dashboard_control_panel()