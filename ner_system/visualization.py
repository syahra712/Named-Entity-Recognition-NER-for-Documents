"""
Visualization: bar charts, confusion-style heatmaps, entity distribution plots.
All figures saved to /figures.
"""

import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np
from typing import Dict, List

FIGURES_DIR = os.path.join(os.path.dirname(__file__), "..", "figures")
os.makedirs(FIGURES_DIR, exist_ok=True)

PALETTE = {
    "spacy_sm": "#2196F3",
    "bert_ner": "#4CAF50",
    "accent": "#FF5722",
    "neutral": "#9E9E9E",
}


def save(fig, name: str):
    path = os.path.join(FIGURES_DIR, name)
    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)
    print(f"  [saved] {path}")
    return path


def plot_model_comparison(metrics_by_model: Dict[str, Dict], filename="fig1_model_comparison.png"):
    models = list(metrics_by_model.keys())
    labels = ["Precision", "Recall", "F1-Score"]
    x = np.arange(len(labels))
    width = 0.35

    fig, ax = plt.subplots(figsize=(9, 5))
    colors = ["#2196F3", "#4CAF50", "#FF9800", "#9C27B0"]
    for i, model in enumerate(models):
        vals = [
            metrics_by_model[model]["precision"],
            metrics_by_model[model]["recall"],
            metrics_by_model[model]["f1"],
        ]
        offset = (i - len(models) / 2 + 0.5) * width
        bars = ax.bar(x + offset, vals, width, label=model, color=colors[i % len(colors)], alpha=0.87)
        for bar, val in zip(bars, vals):
            ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.01,
                    f"{val:.3f}", ha="center", va="bottom", fontsize=9, fontweight="bold")

    ax.set_ylim(0, 1.15)
    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=12)
    ax.set_ylabel("Score", fontsize=12)
    ax.set_title("Model Performance Comparison (Precision / Recall / F1)", fontsize=13, fontweight="bold")
    ax.legend(fontsize=10)
    ax.grid(axis="y", alpha=0.3)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    return save(fig, filename)


def plot_per_class_f1(per_class: Dict[str, Dict], model_name: str, filename="fig2_per_class_f1.png"):
    classes = sorted(per_class.keys(), key=lambda c: per_class[c]["f1"], reverse=True)
    f1_vals = [per_class[c]["f1"] for c in classes]
    support = [per_class[c]["support"] for c in classes]

    fig, ax1 = plt.subplots(figsize=(12, 5))
    colors = plt.cm.RdYlGn(np.linspace(0.2, 0.9, len(classes)))
    bars = ax1.barh(classes, f1_vals, color=colors, alpha=0.85)
    for bar, val in zip(bars, f1_vals):
        ax1.text(bar.get_width() + 0.01, bar.get_y() + bar.get_height() / 2,
                 f"{val:.3f}", va="center", fontsize=9)

    ax1.set_xlim(0, 1.15)
    ax1.set_xlabel("F1-Score", fontsize=11)
    ax1.set_title(f"Per-Class F1-Score — {model_name}", fontsize=13, fontweight="bold")
    ax1.axvline(x=0.5, color="red", linestyle="--", alpha=0.4, label="F1=0.5 threshold")
    ax1.legend(fontsize=9)
    ax1.grid(axis="x", alpha=0.3)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    return save(fig, filename)


def plot_entity_distribution(all_entities: List[Dict], filename="fig3_entity_distribution.png"):
    from collections import Counter
    counts = Counter(e["label"] for e in all_entities)
    labels = sorted(counts.keys(), key=lambda k: counts[k], reverse=True)
    values = [counts[l] for l in labels]

    cmap = plt.cm.tab20
    colors = [cmap(i / len(labels)) for i in range(len(labels))]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

    bars = ax1.bar(labels, values, color=colors, alpha=0.88)
    ax1.set_xlabel("Entity Type", fontsize=11)
    ax1.set_ylabel("Count", fontsize=11)
    ax1.set_title("Entity Type Distribution (All Documents)", fontsize=12, fontweight="bold")
    ax1.tick_params(axis="x", rotation=45)
    ax1.grid(axis="y", alpha=0.3)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    for bar, val in zip(bars, values):
        ax1.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.3,
                 str(val), ha="center", va="bottom", fontsize=8)

    wedges, texts, autotexts = ax2.pie(
        values, labels=labels, autopct="%1.1f%%",
        colors=colors, startangle=140,
        pctdistance=0.75, labeldistance=1.05,
    )
    for at in autotexts:
        at.set_fontsize(8)
    ax2.set_title("Entity Type Proportion", fontsize=12, fontweight="bold")

    fig.tight_layout()
    return save(fig, filename)


def plot_domain_f1(domain_metrics: Dict[str, Dict], filename="fig4_domain_f1.png"):
    domains = list(domain_metrics.keys())
    f1s = [domain_metrics[d]["f1"] for d in domains]
    precs = [domain_metrics[d]["precision"] for d in domains]
    recs = [domain_metrics[d]["recall"] for d in domains]

    x = np.arange(len(domains))
    width = 0.28

    fig, ax = plt.subplots(figsize=(13, 5))
    ax.bar(x - width, precs, width, label="Precision", color="#2196F3", alpha=0.85)
    ax.bar(x, recs, width, label="Recall", color="#4CAF50", alpha=0.85)
    ax.bar(x + width, f1s, width, label="F1-Score", color="#FF5722", alpha=0.85)

    ax.set_xticks(x)
    ax.set_xticklabels(domains, rotation=30, ha="right", fontsize=9)
    ax.set_ylim(0, 1.2)
    ax.set_ylabel("Score", fontsize=11)
    ax.set_title("NER Performance by Document Domain", fontsize=13, fontweight="bold")
    ax.legend(fontsize=10)
    ax.grid(axis="y", alpha=0.3)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    return save(fig, filename)


def plot_inference_time(times_by_model: Dict[str, List[float]], filename="fig5_inference_time.png"):
    fig, ax = plt.subplots(figsize=(9, 5))
    colors = ["#2196F3", "#4CAF50", "#FF9800"]
    for i, (model, times) in enumerate(times_by_model.items()):
        ax.plot(range(1, len(times) + 1), times, marker="o", label=model,
                color=colors[i % len(colors)], linewidth=2, markersize=6)

    ax.set_xlabel("Document Index", fontsize=11)
    ax.set_ylabel("Inference Time (ms)", fontsize=11)
    ax.set_title("Inference Time per Document by Model", fontsize=13, fontweight="bold")
    ax.legend(fontsize=10)
    ax.grid(alpha=0.3)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    return save(fig, filename)


def plot_precision_recall_curve(per_class: Dict[str, Dict], model_name: str, filename="fig6_pr_comparison.png"):
    classes = sorted(per_class.keys(), key=lambda c: per_class[c]["support"], reverse=True)[:10]
    precisions = [per_class[c]["precision"] for c in classes]
    recalls = [per_class[c]["recall"] for c in classes]

    fig, ax = plt.subplots(figsize=(8, 8))
    colors = plt.cm.tab10(np.linspace(0, 1, len(classes)))
    for i, (cls, p, r) in enumerate(zip(classes, precisions, recalls)):
        ax.scatter(r, p, s=150, color=colors[i], zorder=5, label=cls)
        ax.annotate(cls, (r, p), textcoords="offset points", xytext=(6, 4),
                    fontsize=8, color=colors[i])

    ax.set_xlim(-0.05, 1.1)
    ax.set_ylim(-0.05, 1.1)
    ax.set_xlabel("Recall", fontsize=12)
    ax.set_ylabel("Precision", fontsize=12)
    ax.set_title(f"Precision vs Recall per Entity Type — {model_name}", fontsize=12, fontweight="bold")
    ax.axline((0, 0), (1, 1), linestyle="--", color="gray", alpha=0.4, label="P=R diagonal")
    ax.legend(loc="lower left", fontsize=8, ncol=2)
    ax.grid(alpha=0.3)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    return save(fig, filename)


def plot_error_analysis(tp: int, fp: int, fn: int, model_name: str, filename="fig7_error_analysis.png"):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 5))

    categories = ["True Positives\n(Correct)", "False Positives\n(Over-predicted)", "False Negatives\n(Missed)"]
    values = [tp, fp, fn]
    colors = ["#4CAF50", "#FF5722", "#FF9800"]
    bars = ax1.bar(categories, values, color=colors, alpha=0.85, edgecolor="white", linewidth=1.5)
    for bar, val in zip(bars, values):
        ax1.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.3,
                 str(val), ha="center", va="bottom", fontsize=12, fontweight="bold")
    ax1.set_title(f"Error Analysis — {model_name}", fontsize=12, fontweight="bold")
    ax1.set_ylabel("Count", fontsize=11)
    ax1.grid(axis="y", alpha=0.3)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    wedges, texts, autotexts = ax2.pie(
        values, labels=categories, autopct="%1.1f%%",
        colors=colors, startangle=90, pctdistance=0.75,
    )
    for at in autotexts:
        at.set_fontsize(10)
    ax2.set_title("Error Breakdown (%)", fontsize=12, fontweight="bold")

    fig.tight_layout()
    return save(fig, filename)
