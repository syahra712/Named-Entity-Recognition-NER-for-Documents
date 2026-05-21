"""
Evaluation utilities: precision, recall, F1 at entity and token level.
"""

from typing import List, Dict, Tuple
from collections import defaultdict


def compute_entity_metrics(
    predicted: List[Tuple[str, str]],
    ground_truth: List[Tuple[str, str]],
) -> Dict:
    """Strict entity-level matching: (text, label) pairs must both match."""
    pred_set = set((t.lower().strip(), l) for t, l in predicted)
    gt_set = set((t.lower().strip(), l) for t, l in ground_truth)

    tp = len(pred_set & gt_set)
    fp = len(pred_set - gt_set)
    fn = len(gt_set - pred_set)

    precision = tp / (tp + fp) if (tp + fp) > 0 else 0.0
    recall = tp / (tp + fn) if (tp + fn) > 0 else 0.0
    f1 = (2 * precision * recall) / (precision + recall) if (precision + recall) > 0 else 0.0

    return {
        "precision": round(precision, 4),
        "recall": round(recall, 4),
        "f1": round(f1, 4),
        "tp": tp,
        "fp": fp,
        "fn": fn,
    }


def compute_per_class_metrics(
    predicted: List[Tuple[str, str]],
    ground_truth: List[Tuple[str, str]],
) -> Dict[str, Dict]:
    """Per entity-type precision, recall, F1."""
    classes = set(l for _, l in ground_truth) | set(l for _, l in predicted)
    results = {}
    for cls in sorted(classes):
        pred_cls = set(t.lower() for t, l in predicted if l == cls)
        gt_cls = set(t.lower() for t, l in ground_truth if l == cls)
        tp = len(pred_cls & gt_cls)
        fp = len(pred_cls - gt_cls)
        fn = len(gt_cls - pred_cls)
        p = tp / (tp + fp) if (tp + fp) > 0 else 0.0
        r = tp / (tp + fn) if (tp + fn) > 0 else 0.0
        f = (2 * p * r) / (p + r) if (p + r) > 0 else 0.0
        support = len(gt_cls)
        results[cls] = {
            "precision": round(p, 4),
            "recall": round(r, 4),
            "f1": round(f, 4),
            "support": support,
            "tp": tp,
            "fp": fp,
            "fn": fn,
        }
    return results


def iob_to_spans(tokens: List[str], labels: List[str]) -> List[Tuple[str, str]]:
    """Convert IOB2 token labels to (span_text, entity_type) pairs."""
    spans = []
    current_tokens = []
    current_label = None
    for token, label in zip(tokens, labels):
        if label.startswith("B-"):
            if current_tokens:
                spans.append((" ".join(current_tokens), current_label))
            current_tokens = [token]
            current_label = label[2:]
        elif label.startswith("I-") and current_label == label[2:]:
            current_tokens.append(token)
        else:
            if current_tokens:
                spans.append((" ".join(current_tokens), current_label))
            current_tokens = []
            current_label = None
    if current_tokens:
        spans.append((" ".join(current_tokens), current_label))
    return spans


def compute_macro_avg(per_class: Dict[str, Dict]) -> Dict:
    if not per_class:
        return {"precision": 0.0, "recall": 0.0, "f1": 0.0}
    p = sum(v["precision"] for v in per_class.values()) / len(per_class)
    r = sum(v["recall"] for v in per_class.values()) / len(per_class)
    f = sum(v["f1"] for v in per_class.values()) / len(per_class)
    return {"precision": round(p, 4), "recall": round(r, 4), "f1": round(f, 4)}


def compute_weighted_avg(per_class: Dict[str, Dict]) -> Dict:
    total = sum(v["support"] for v in per_class.values())
    if total == 0:
        return {"precision": 0.0, "recall": 0.0, "f1": 0.0}
    p = sum(v["precision"] * v["support"] for v in per_class.values()) / total
    r = sum(v["recall"] * v["support"] for v in per_class.values()) / total
    f = sum(v["f1"] * v["support"] for v in per_class.values()) / total
    return {"precision": round(p, 4), "recall": round(r, 4), "f1": round(f, 4)}
