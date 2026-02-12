from models.analytics import get_sales_summary

def generate_ai_insights(inventory, bills):
    summary = get_sales_summary(bills)

    insights = []

    for item, data in summary.items():
        if data["total_sold"] > 50:
            insights.append({
                "item": item,
                "type": "High Demand",
                "message": f"{item} is selling fast. Consider increasing stock."
            })

        if inventory[item]["stock"] < 10:
            insights.append({
                "item": item,
                "type": "Low Stock",
                "message": f"{item} stock is low. Reorder soon."
            })

    if not insights:
        insights.append({
            "type": "Stable",
            "message": "Inventory levels look healthy. No action needed."
        })

    return insights
