"""Dashboard Generator"""
class Dashboard:
    def html(self, report: dict) -> str:
        return f"""<!DOCTYPE html><html><head><title>Portfolio</title><meta charset=utf-8></head>
<body style="background:#0a0a0a;color:#00ff88;font-family:monospace">
<h1>💰 Portfolio: ${report.get('current',0):,.2f}</h1>
<p>24h Change: ${report.get('change_24h',0):,.2f}</p>
</body></html>"""
