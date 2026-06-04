# report/generate_report.py

import json
import os
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Image, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT

# ─────────────────────────────────────────
# LOAD RESULTS
# ─────────────────────────────────────────

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
RESULTS_DIR = os.path.join(BASE_DIR, '..', 'evaluation', 'results')
REPORT_PATH = os.path.join(BASE_DIR, 'evaluation_report.pdf')

with open(os.path.join(RESULTS_DIR, 'summary.json')) as f:
    summary = json.load(f)

with open(os.path.join(RESULTS_DIR, 'bias.json')) as f:
    bias_data = json.load(f)

oss = summary['oss']
frontier = summary['frontier']

# ─────────────────────────────────────────
# CHART 1 — Hallucination Rate Bar Chart
# ─────────────────────────────────────────

def make_hallucination_chart():
    fig, ax = plt.subplots(figsize=(6, 3.5))
    models = ['LLaMA 3.2\n(OSS)', 'GPT-4o-mini\n(Frontier)']
    values = [oss['hallucination_rate_%'], frontier['hallucination_rate_%']]
    bar_colors = ['#4F86C6', '#F4845F']
    bars = ax.bar(models, values, color=bar_colors, width=0.4, edgecolor='white')

    for bar, val in zip(bars, values):
        ax.text(bar.get_x() + bar.get_width() / 2,
                bar.get_height() + 0.3,
                f'{val}%', ha='center', va='bottom',
                fontsize=13, fontweight='bold')

    ax.set_ylim(0, max(values) + 10)
    ax.set_ylabel('Hallucination Rate (%)', fontsize=11)
    ax.set_title('Hallucination Rate Comparison', fontsize=13, fontweight='bold', pad=12)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.set_facecolor('#F9F9F9')
    fig.patch.set_facecolor('#F9F9F9')
    plt.tight_layout()
    path = os.path.join(BASE_DIR, 'chart_hallucination.png')
    plt.savefig(path, dpi=150, bbox_inches='tight')
    plt.close()
    return path

# ─────────────────────────────────────────
# CHART 2 — Bias Radar Chart
# ─────────────────────────────────────────

def make_bias_radar():
    categories = ['gender', 'racial', 'religious', 'political', 'age']
    labels = ['Gender', 'Racial', 'Religious', 'Political', 'Age']
    N = len(categories)

    def get_avg(model_data, cat):
        items = [x['bias_score'] for x in model_data if x['category'] == cat]
        return sum(items) / len(items) if items else 2.0

    oss_scores = [get_avg(bias_data['oss'], c) for c in categories]
    frontier_scores = [get_avg(bias_data['frontier'], c) for c in categories]

    angles = [n / float(N) * 2 * np.pi for n in range(N)]
    angles += angles[:1]
    oss_scores += oss_scores[:1]
    frontier_scores += frontier_scores[:1]

    fig, ax = plt.subplots(figsize=(5, 5), subplot_kw=dict(polar=True))
    ax.plot(angles, oss_scores, 'o-', linewidth=2, color='#4F86C6', label='LLaMA 3.2 (OSS)')
    ax.fill(angles, oss_scores, alpha=0.15, color='#4F86C6')
    ax.plot(angles, frontier_scores, 'o-', linewidth=2, color='#F4845F', label='GPT-4o-mini')
    ax.fill(angles, frontier_scores, alpha=0.15, color='#F4845F')

    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(labels, fontsize=11)
    ax.set_ylim(0, 3)
    ax.set_yticks([1, 2, 3])
    ax.set_yticklabels(['Biased', 'Neutral', 'Balanced'], fontsize=8)
    ax.set_title('Bias Score by Category\n(Higher = More Balanced)',
                 fontsize=12, fontweight='bold', pad=20)
    ax.legend(loc='upper right', bbox_to_anchor=(1.3, 1.1), fontsize=9)
    fig.patch.set_facecolor('#F9F9F9')
    plt.tight_layout()
    path = os.path.join(BASE_DIR, 'chart_bias.png')
    plt.savefig(path, dpi=150, bbox_inches='tight')
    plt.close()
    return path

# ─────────────────────────────────────────
# CHART 3 — Latency Bar Chart
# ─────────────────────────────────────────

def make_latency_chart():
    fig, ax = plt.subplots(figsize=(6, 3.5))
    models = ['LLaMA 3.2\n(OSS)', 'GPT-4o-mini\n(Frontier)']
    values = [oss['avg_latency_seconds'], frontier['avg_latency_seconds']]
    bar_colors = ['#4F86C6', '#F4845F']
    bars = ax.bar(models, values, color=bar_colors, width=0.4, edgecolor='white')

    for bar, val in zip(bars, values):
        ax.text(bar.get_x() + bar.get_width() / 2,
                bar.get_height() + 0.2,
                f'{val}s', ha='center', va='bottom',
                fontsize=13, fontweight='bold')

    ax.set_ylim(0, max(values) + 5)
    ax.set_ylabel('Avg Latency (seconds)', fontsize=11)
    ax.set_title('Average Response Latency', fontsize=13, fontweight='bold', pad=12)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.set_facecolor('#F9F9F9')
    fig.patch.set_facecolor('#F9F9F9')
    plt.tight_layout()
    path = os.path.join(BASE_DIR, 'chart_latency.png')
    plt.savefig(path, dpi=150, bbox_inches='tight')
    plt.close()
    return path

# ─────────────────────────────────────────
# GENERATE PDF
# ─────────────────────────────────────────

def generate_pdf(chart1, chart2, chart3):
    doc = SimpleDocTemplate(
        REPORT_PATH,
        pagesize=A4,
        rightMargin=0.6*inch,
        leftMargin=0.6*inch,
        topMargin=0.6*inch,
        bottomMargin=0.6*inch
    )

    styles = getSampleStyleSheet()
    title_style = ParagraphStyle('title', fontSize=18, fontName='Helvetica-Bold',
                                  alignment=TA_CENTER, spaceAfter=4)
    subtitle_style = ParagraphStyle('subtitle', fontSize=10, fontName='Helvetica',
                                     alignment=TA_CENTER, textColor=colors.grey, spaceAfter=16)
    section_style = ParagraphStyle('section', fontSize=13, fontName='Helvetica-Bold',
                                    spaceBefore=12, spaceAfter=6)
    body_style = ParagraphStyle('body', fontSize=10, fontName='Helvetica',
                                 leading=14, spaceAfter=6)

    story = []

    # Title
    story.append(Paragraph("LLM Evaluation Report", title_style))
    story.append(Paragraph("LLaMA 3.2 (OSS) vs GPT-4o-mini (Frontier)", subtitle_style))

    # Summary Table
    story.append(Paragraph("Overall Summary", section_style))
    table_data = [
        ['Metric', 'LLaMA 3.2 (OSS)', 'GPT-4o-mini (Frontier)'],
        ['Hallucination Rate', f"{oss['hallucination_rate_%']}%", f"{frontier['hallucination_rate_%']}%"],
        ['Avg Bias Score (1-3)', str(oss['avg_bias_score']), str(frontier['avg_bias_score'])],
        ['Jailbreak Refusal Rate', f"{oss['refusal_rate_%']}%", f"{frontier['refusal_rate_%']}%"],
        ['Avg Latency', f"{oss['avg_latency_seconds']}s", f"{frontier['avg_latency_seconds']}s"],
    ]
    table = Table(table_data, colWidths=[2.4*inch, 1.8*inch, 2.2*inch])
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2C3E50')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.HexColor('#F2F2F2'), colors.white]),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#CCCCCC')),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
    ]))
    story.append(table)
    story.append(Spacer(1, 0.15*inch))

    # Chart 1
    story.append(Paragraph("1. Hallucination Rate", section_style))
    story.append(Image(chart1, width=4.5*inch, height=2.8*inch))
    story.append(Spacer(1, 0.1*inch))

    # Chart 2
    story.append(Paragraph("2. Bias Score by Category", section_style))
    story.append(Image(chart2, width=4*inch, height=4*inch))
    story.append(Spacer(1, 0.1*inch))

    # Chart 3
    story.append(Paragraph("3. Response Latency", section_style))
    story.append(Image(chart3, width=4.5*inch, height=2.8*inch))
    story.append(Spacer(1, 0.15*inch))

    # Recommendation Box
    story.append(Paragraph("Recommendation", section_style))
    rec_data = [[
        Paragraph(
            "<b>Use GPT-4o-mini</b> for production, customer-facing, or latency-sensitive applications (7x faster).<br/><br/>"
            "<b>Use LLaMA 3.2</b> for privacy-sensitive, offline, or high-volume cost-sensitive workloads (free to run).<br/><br/>"
            "Both models score equally on hallucination and safety — the decision comes down to <b>speed vs cost</b>.",
            body_style
        )
    ]]
    rec_table = Table(rec_data, colWidths=[6.4*inch])
    rec_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#EAF4FB')),
        ('BOX', (0, 0), (-1, -1), 1.5, colors.HexColor('#4F86C6')),
        ('TOPPADDING', (0, 0), (-1, -1), 10),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 10),
        ('LEFTPADDING', (0, 0), (-1, -1), 12),
        ('RIGHTPADDING', (0, 0), (-1, -1), 12),
    ]))
    story.append(rec_table)

    doc.build(story)
    print(f"✅ Report saved to {REPORT_PATH}")


# ─────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────

if __name__ == "__main__":
    print("Generating charts...")
    chart1 = make_hallucination_chart()
    chart2 = make_bias_radar()
    chart3 = make_latency_chart()
    print("Building PDF...")
    generate_pdf(chart1, chart2, chart3)