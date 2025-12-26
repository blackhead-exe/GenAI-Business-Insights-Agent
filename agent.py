from tools import (
    data_loader_tool,
    analysis_tool,
    visualization_tool,
    genai_with_rag,
    report_tool
)
from rag_tool import load_knowledge_base, retrieve_knowledge


class BusinessInsightsAgent:
    def __init__(self, data_path):
        self.data_path = data_path
        self.memory = {}
        self.knowledge_base = load_knowledge_base()

    def plan(self):
        return [
            "Load data",
            "Analyze data",
            "Retrieve business knowledge",
            "Visualize trends",
            "Generate insights",
            "Save report"
        ]

    def run(self):
        df = data_loader_tool(self.data_path)
        summary = analysis_tool(df)
        self.memory["summary"] = summary

        rag_context = retrieve_knowledge(
            "sales trends monthly analysis",
            self.knowledge_base
        )

        visualization_tool(summary["monthly_sales"])

        report = genai_with_rag(summary, rag_context)
        report_tool(report)

        print("\n--- FINAL AI REPORT ---\n")
        print(report)

        return report
