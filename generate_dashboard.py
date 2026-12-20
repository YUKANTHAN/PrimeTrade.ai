import json
import os

def generate():
    data_path = r'C:\Mini project\DeepThought Culture Ventures\analytics_optimized.json'
    with open(data_path, 'r') as f:
        data = json.load(f)

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Primetrade.ai | Premium Trading Intelligence</title>
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;700&family=JetBrains+Mono&display=swap" rel="stylesheet">
    <style>
        :root {{
            --primary: #3b82f6;
            --primary-glow: rgba(59, 130, 246, 0.5);
            --bg: #020617;
            --card: rgba(15, 23, 42, 0.6);
            --border: rgba(255, 255, 255, 0.08);
            --text: #f8fafc;
            --text-muted: #94a3b8;
            --green: #10b981;
            --red: #ef4444;
            --gold: #f59e0b;
        }}

        * {{ margin: 0; padding: 0; box-sizing: border-box; cursor: default; }}
        body {{
            background: var(--bg);
            color: var(--text);
            font-family: 'Outfit', sans-serif;
            overflow-x: hidden;
            background-image: 
                radial-gradient(circle at 0% 0%, rgba(59, 130, 246, 0.15) 0%, transparent 50%),
                radial-gradient(circle at 100% 100%, rgba(139, 92, 246, 0.1) 0%, transparent 50%);
            min-height: 100vh;
        }}

        .glass {{
            background: var(--card);
            backdrop-filter: blur(12px);
            border: 1px solid var(--border);
            border-radius: 24px;
            box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
        }}

        nav {{
            padding: 2rem 4rem;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }}

        .logo {{
            font-size: 1.5rem;
            font-weight: 700;
            letter-spacing: -1px;
            background: linear-gradient(to right, #60a5fa, #a78bfa);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }}

        .container {{
            max-width: 1400px;
            margin: 0 auto;
            padding: 0 4rem 4rem;
        }}

        .header-grid {{
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 1.5rem;
            margin-bottom: 3rem;
        }}

        .kpi-card {{
            padding: 2rem;
            position: relative;
            overflow: hidden;
        }}

        .kpi-card::after {{
            content: '';
            position: absolute;
            top: 0; right: 0;
            width: 100px; height: 100px;
            background: var(--primary-glow);
            filter: blur(80px);
            opacity: 0.3;
        }}

        .kpi-label {{ font-size: 0.8rem; color: var(--text-muted); text-transform: uppercase; letter-spacing: 2px; margin-bottom: 0.5rem; }}
        .kpi-value {{ font-size: 2.2rem; font-weight: 700; font-family: 'JetBrains Mono', monospace; }}

        .main-grid {{
            display: grid;
            grid-template-columns: 2fr 1fr;
            gap: 2rem;
        }}

        .chart-box {{
            padding: 2rem;
            margin-bottom: 2rem;
        }}

        .chart-title {{
            font-size: 1.1rem;
            font-weight: 600;
            margin-bottom: 1.5rem;
            display: flex;
            align-items: center;
            gap: 0.5rem;
        }}

        .chart-title::before {{
            content: '';
            width: 4px; height: 16px;
            background: var(--primary);
            border-radius: 2px;
        }}

        table {{ width: 100%; border-collapse: collapse; margin-top: 1rem; }}
        th {{ text-align: left; padding: 1rem; color: var(--text-muted); font-size: 0.75rem; text-transform: uppercase; border-bottom: 1px solid var(--border); }}
        td {{ padding: 1.2rem 1rem; font-size: 0.9rem; border-bottom: 1px solid rgba(255,255,255,0.02); font-family: 'JetBrains Mono', monospace; }}

        .tag {{
            padding: 4px 12px;
            border-radius: 100px;
            font-size: 0.7rem;
            font-weight: 600;
            background: rgba(59, 130, 246, 0.1);
            border: 1px solid rgba(59, 130, 246, 0.2);
            color: var(--primary);
        }}

        .val-up {{ color: var(--green); }}
        .val-down {{ color: var(--red); }}

        @media (max-width: 1000px) {{
            .header-grid {{ grid-template-columns: 1fr 1fr; }}
            .main-grid {{ grid-template-columns: 1fr; }}
            nav, .container {{ padding-left: 2rem; padding-right: 2rem; }}
        }}
    </style>
</head>
<body>
    <nav>
        <div class="logo">PRIMETRADE.AI // CORE</div>
        <div class="tag">V2.0 OPTIMIZED</div>
    </nav>

    <div class="container">
        <div class="header-grid">
            <div class="glass kpi-card">
                <div class="kpi-label">Volume USD</div>
                <div class="kpi-value">${{data['summary']['total_volume']:,.0f}}</div>
            </div>
            <div class="glass kpi-card">
                <div class="kpi-label">Cumulative PnL</div>
                <div class="kpi-value val-up">${{data['summary']['total_pnl']:,.0f}}</div>
            </div>
            <div class="glass kpi-card">
                <div class="kpi-label">Execution Winrate</div>
                <div class="kpi-value">{data['summary']['win_rate']}%</div>
            </div>
            <div class="glass kpi-card">
                <div class="kpi-label">Market Cycle</div>
                <div class="kpi-value" style="color: var(--gold)">{data['sentiment_stats'][-1]['classification'].upper()}</div>
            </div>
        </div>

        <div class="main-grid">
            <div class="left-col">
                <div class="glass chart-box">
                    <div class="chart-title">PnL Efficiency vs Market Sentiment</div>
                    <canvas id="sentBar" height="300"></canvas>
                </div>

                <div class="glass chart-box">
                    <div class="chart-title">Execution Winrate Over Time (7D SMA)</div>
                    <canvas id="timeLine" height="300"></canvas>
                </div>
            </div>

            <div class="right-col">
                <div class="glass chart-box">
                    <div class="chart-title">Top Alpha Traders</div>
                    <table>
                        <thead>
                            <tr>
                                <th>Account</th>
                                <th>Win%</th>
                                <th>PnL</th>
                            </tr>
                        </thead>
                        <tbody id="traderTable"></tbody>
                    </table>
                </div>

                <div class="glass chart-box">
                    <div class="chart-title">Hourly Activity Heatmap</div>
                    <canvas id="hourlyChart" height="200"></canvas>
                </div>
            </div>
        </div>
    </div>

    <script>
        const data = {json.dumps(data)};

        // Styles
        Chart.defaults.color = '#94a3b8';
        Chart.defaults.font.family = 'JetBrains Mono';

        // 1. Sentiment Bar
        new Chart(document.getElementById('sentBar'), {{
            type: 'bar',
            data: {{
                labels: data.sentiment_stats.map(s => s.classification),
                datasets: [{{
                    label: 'Total PnL ($)',
                    data: data.sentiment_stats.map(s => s.pnl),
                    backgroundColor: ['#ef4444', '#f97316', '#eab308', '#22c55e', '#10b981'],
                    borderRadius: 12,
                    borderSkipped: false
                }}]
            }},
            options: {{
                responsive: true,
                plugins: {{ legend: {{ display: false }} }},
                scales: {{ y: {{ grid: {{ color: 'rgba(255,255,255,0.05)' }} }} }}
            }}
        }});

        // 2. Timeline
        new Chart(document.getElementById('timeLine'), {{
            type: 'line',
            data: {{
                labels: data.timeseries.dates,
                datasets: [
                    {{
                        label: 'Win Rate',
                        data: data.timeseries.winrate.map(v => v * 100),
                        borderColor: '#3b82f6',
                        borderWidth: 3,
                        pointRadius: 0,
                        tension: 0.4,
                        fill: true,
                        backgroundColor: 'rgba(59, 130, 246, 0.05)'
                    }},
                    {{
                        label: 'F&G Index',
                        data: data.timeseries.fg,
                        borderColor: '#f59e0b',
                        borderWidth: 2,
                        borderDash: [5, 5],
                        pointRadius: 0,
                        tension: 0.4,
                        yAxisID: 'y1'
                    }}
                ]
            }},
            options: {{
                responsive: true,
                scales: {{
                    y: {{ grid: {{ display: false }} }},
                    y1: {{ position: 'right', grid: {{ display: false }}, min: 0, max: 100 }}
                }}
            }}
        }});

        // 3. Hourly
        new Chart(document.getElementById('hourlyChart'), {{
            type: 'line',
            data: {{
                labels: Array.from({{length: 24}}, (_, i) => i + ':00'),
                datasets: [{{
                    label: 'Hourly PnL Sum',
                    data: data.hourly,
                    borderColor: '#10b981',
                    backgroundColor: 'rgba(16, 185, 129, 0.1)',
                    fill: true,
                    tension: 0.4,
                    pointRadius: 2
                }}]
            }},
            options: {{
                responsive: true,
                plugins: {{ legend: {{ display: false }} }},
                scales: {{ x: {{ grid: {{ display: false }} }}, y: {{ display: false }} }}
            }}
        }});

        // 4. Trader Table
        const tbody = document.getElementById('traderTable');
        data.top_traders.forEach(t => {{
            const row = `<tr>
                <td>${{t.short_addr}}</td>
                <td>${{(t.wr * 100).toFixed(1)}}%</td>
                <td class="${{t.pnl > 0 ? 'val-up' : 'val-down'}}">${{t.pnl.toLocaleString()}}</td>
            </tr>`;
            tbody.innerHTML += row;
        }});

    </script>
</body>
</html>
"""
    with open(r'C:\Mini project\DeepThought Culture Ventures\dashboard_enhanced.html', 'w', encoding='utf-8') as f:
        f.write(html)
    print("Enhanced dashboard generated.")

if __name__ == "__main__":
    generate()
