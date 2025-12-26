import pandas as pd
import matplotlib.pyplot as plt


def data_loader_tool(path):
    return pd.read_csv(path)


import pandas as pd
import matplotlib.pyplot as plt

def analysis_tool(df):
    # Convert Order Date correctly (day first)
    df['Order Date'] = pd.to_datetime(
        df['Order Date'],
        dayfirst=True,
        errors='coerce'
    )

    # Create Month column
    df['Month'] = df['Order Date'].dt.to_period('M')

    # Monthly sales
    monthly_sales = df.groupby('Month')['Sales'].sum()

    summary = {
        "total_sales": df['Sales'].sum(),
        "average_sales": df['Sales'].mean(),
        "monthly_sales": monthly_sales
    }

    return summary




def visualization_tool(monthly_sales):
    plt.figure()
    monthly_sales.plot(marker="o")
    plt.title("Monthly Sales Trend")
    plt.xlabel("Month")
    plt.ylabel("Sales")
    plt.grid(True)
    plt.show()


def genai_with_rag(summary, rag_context):
    report = f"""
AI BUSINESS INSIGHTS REPORT

Retrieved Business Knowledge:
{rag_context}

Data Summary:
Total Sales: {summary['total_sales']}
Best Month: {summary['best_month']}
Worst Month: {summary['worst_month']}

Insights:
- Sales trends were analyzed month-wise.
- Business rules were applied before insight generation.
- Visual trends support numerical analysis.

Conclusion:
This report was generated using an Agent-based workflow with Retrieval-Augmented Generation.
"""
    return report


def report_tool(report):
    with open("final_report.txt", "w") as f:
        f.write(report)
