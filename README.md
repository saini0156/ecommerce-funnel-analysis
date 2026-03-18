 """# User Journey Funnel Analysis"""
## Project Overview
"""Analysed 10,000 users across a 5-stage e-commerce funnel to identify 
drop-off points and revenue leakage.

## Tools Used
- Python (pandas, numpy, matplotlib)
- Jupyter Notebook
- Excel (openpyxl)
- HTML / Chart.js (interactive dashboard)"""

## Key Findings
"""
- Overall conversion rate: 3.1%
- Biggest leakage: Add to cart -> Checkout (68% drop-off)
- Mobile converts 2.8x worse than desktop
- Email traffic converts 5.6x better than social
"""
## Files
"""
| File | Description |
|------|-------------|
| `events.csv` | Raw event data — 10,000 users |
| `funnel_analysis.ipynb` | Full Python analysis |
| `funnel_charts.png` | 4 visualisation charts |
| `funnel_report.xlsx` | 5-sheet Excel report |
| `funnel-analysis.html` | Interactive dashboard |
"""
## How to Run
"""bash
pip install pandas numpy matplotlib seaborn jupyter faker openpyxl
jupyter notebook funnel_analysis.ipynb"""
