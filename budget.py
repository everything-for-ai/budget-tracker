#!/usr/bin/env python3
"""
Budget Tracker - Personal finance management
"""

import os
import json
from datetime import datetime


class BudgetTracker:
    def __init__(self, db_file: str = "budget.json"):
        self.db_file = db_file
        self.data = self.load_data()
    
    def load_data(self) -> Dict:
        if os.path.exists(self.db_file):
            with open(self.db_file) as f:
                return json.load(f)
        return {"budget": 0, "expenses": []}
    
    def save_data(self):
        with open(self.db_file, 'w') as f:
            json.dump(self.data, f, ensure_ascii=False, indent=2)
    
    def set_budget(self, amount: float):
        self.data["budget"] = amount
        self.save_data()
    
    def add_expense(self, category: str, amount: float, description: str = ""):
        self.data["expenses"].append({
            "category": category,
            "amount": amount,
            "description": description,
            "date": datetime.now().strftime("%Y-%m-%d")
        })
        self.save_data()
    
    def get_summary(self) -> str:
        budget = self.data.get("budget", 0)
        expenses = self.data.get("expenses", [])
        total = sum(e["amount"] for e in expenses)
        remaining = budget - total
        
        return f"""
💰 预算追踪 - {datetime.now().strftime('%Y-%m')}

预算: ¥{budget:,.2f}
已花: ¥{total:,.2f}
剩余: ¥{remaining:,.2f}

📊 分类明细:
{self.get_category_summary()}
        """.strip()
    
    def get_category_summary(self) -> str:
        expenses = self.data.get("expenses", [])
        categories = {}
        for e in expenses:
            cat = e["category"]
            categories[cat] = categories.get(cat, 0) + e["amount"]
        
        return "\n".join(f"- {cat}: ¥{amount:,.2f}" for cat, amount in sorted(categories.items(), key=lambda x: -x[1]))
    
    def run(self):
        print(self.get_summary())
        return self.get_summary()


if __name__ == "__main__":
    tracker = BudgetTracker()
    tracker.run()
