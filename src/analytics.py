"""Portfolio Analytics"""
class PortfolioAnalytics:
    def __init__(self): self.history = []
    def add_snapshot(self, balances: dict): self.history.append({"time":__import__('time').time(),"balances":balances})
    def total_value(self, balances: dict) -> float: return sum(v.get("usd_value",0) for v in balances.values())
    def daily_change(self) -> float:
        if len(self.history)<2: return 0.0
        return self.total_value(self.history[-1]["balances"]) - self.total_value(self.history[-2]["balances"])
    def report(self) -> dict:
        if not self.history: return {}
        return {"current":self.total_value(self.history[-1]["balances"]),"change_24h":self.daily_change(),"snapshots":len(self.history)}
