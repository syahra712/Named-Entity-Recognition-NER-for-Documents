<div align="center">

<img src="https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
<img src="https://img.shields.io/badge/spaCy-3.8-09A3D5?style=for-the-badge&logo=spacy&logoColor=white"/>
<img src="https://img.shields.io/badge/HuggingFace-Transformers-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black"/>
<img src="https://img.shields.io/badge/BERT-NER-FF6B6B?style=for-the-badge&logo=google&logoColor=white"/>
<img src="https://img.shields.io/badge/PyTorch-2.2-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white"/>

<br/><br/>

# 🏷️ Named Entity Recognition (NER) for Documents

### *Automatically identifying and classifying named entities across diverse real-world document domains*

**Bahria University · Department of Computer Science · NLP Assignment (CEP, CLO 4)**

<br/>

| Metric | spaCy sm | BERT NER |
|:------:|:--------:|:--------:|
| **Precision** | `0.7685` | `0.5326` |
| **Recall** | `0.7345` | `0.8033` |
| **F1-Score** | `0.7511` | `0.6405` |
| **Avg. Inference** | `29.5 ms` ⚡ | `252.3 ms` |

</div>

---

## 📌 What is This?

This project implements a complete **Named Entity Recognition (NER)** pipeline that processes unstructured text documents and extracts named entities — people, organizations, locations, dates, money, and more — with measurable precision and recall.

Two state-of-the-art approaches are compared side-by-side:
- 🔵 **spaCy `en_core_web_sm`** — fast CNN-based pipeline with 18 entity types (OntoNotes 5.0)
- 🟢 **BERT NER (`dslim/bert-base-NER`)** — transformer model fine-tuned on CoNLL-2003

Experiments run across **8 real-world document domains**: Technology, Medical, Legal, Finance, Sports, Science, Entertainment, and Politics.

---

## 🗂️ Project Structure

```
📦 Named-Entity-Recognition-NER-for-Documents
 ┣ 📂 ner_system/
 ┃ ┣ 📄 pipeline.py          # spaCy + HuggingFace model wrappers
 ┃ ┣ 📄 evaluation.py        # Precision / Recall / F1 metrics engine
 ┃ ┗ 📄 visualization.py     # 11 publication-quality figures (matplotlib)
 ┣ 📂 data/
 ┃ ┗ 📄 sample_documents.py  # 8 annotated documents + 12 IOB2 sentences
 ┣ 📂 figures/               # Generated PNG charts (auto-created on run)
 ┣ 📂 results/               # JSON experiment output (auto-created on run)
 ┣ 📄 run_experiments.py     # ← Main entry point
 ┣ 📄 NER_System_Report.docx # Full academic report (9 sections, 11 figures)
 ┗ 📄 README.md
```

---

## 🚀 Quick Start

### 1 · Clone the repository

```bash
git clone https://github.com/syahra712/Named-Entity-Recognition-NER-for-Documents.git
cd Named-Entity-Recognition-NER-for-Documents
```

### 2 · Install dependencies

```bash
pip install spacy transformers torch matplotlib numpy
```

### 3 · Download the spaCy model

```bash
python3 -m spacy download en_core_web_sm
```

### 4 · Fix tokenizers version *(required for HuggingFace)*

```bash
pip install tokenizers==0.20.3
```

### 5 · Run the experiments

```bash
python3 run_experiments.py
```

> 💡 The BERT model (`dslim/bert-base-NER`, ~400 MB) downloads automatically on first run. Internet required once only.  
> ⏱️ Total runtime: ~50–60 seconds

---

## 📊 Sample Output

```
============================================================
  EXPERIMENT 1: spaCy en_core_web_sm
============================================================
  [doc_001] Technology / Business
    Predicted: 13 | GT: 13 | P=0.818 R=0.818 F1=0.818
  [doc_003] Legal / Government
    Predicted: 12 | GT: 11 | P=0.500 R=0.545 F1=0.522
  [doc_008] Politics / International
    Predicted: 17 | GT: 17 | P=0.941 R=0.941 F1=0.941

  Overall — P=0.7685  R=0.7345  F1=0.7511
  Avg inference: 29.5 ms

============================================================
  FINAL SUMMARY
============================================================
  Metric                   spaCy sm     BERT NER
  ─────────────────────────────────────────────
  Precision                  0.7685       0.5326
  Recall                     0.7345       0.8033
  F1                         0.7511       0.6405
  Avg Inference (ms)           29.5        252.3
```

---

## 🖼️ Generated Figures

After running, `11 PNG figures` are saved to `figures/`:

| # | File | Description |
|---|------|-------------|
| 1 | `fig1_model_comparison.png` | Overall P / R / F1 — spaCy vs BERT |
| 2 | `fig2a_spacy_per_class_f1.png` | spaCy F1 per entity type |
| 3 | `fig2b_bert_per_class_f1.png` | BERT F1 per entity type |
| 4 | `fig3_entity_distribution.png` | Entity distribution (bar + pie) |
| 5 | `fig4a_spacy_domain_f1.png` | spaCy performance by domain |
| 6 | `fig4b_bert_domain_f1.png` | BERT performance by domain |
| 7 | `fig5_inference_time.png` | Inference time per document |
| 8 | `fig6a_spacy_pr.png` | Precision vs Recall scatter (spaCy) |
| 9 | `fig6b_bert_pr.png` | Precision vs Recall scatter (BERT) |
| 10 | `fig7a_spacy_errors.png` | TP / FP / FN error breakdown (spaCy) |
| 11 | `fig7b_bert_errors.png` | TP / FP / FN error breakdown (BERT) |

---

## 🧠 Entity Types Recognized

The spaCy pipeline recognizes **18 OntoNotes entity types**:

| Type | Description | Example |
|------|-------------|---------|
| `PERSON` | People, incl. fictional | *Satya Nadella, Lionel Messi* |
| `ORG` | Companies, agencies, institutions | *NASA, Goldman Sachs* |
| `GPE` | Countries, cities, states | *Pakistan, New York City* |
| `DATE` | Absolute or relative dates | *June 2023, Monday* |
| `MONEY` | Monetary values | *$68.7 billion* |
| `PERCENT` | Percentages | *12%, 34%* |
| `EVENT` | Named events | *FIFA World Cup, G7 Summit* |
| `LAW` | Named legal documents | *Brown v. Board of Education* |
| `NORP` | Nationalities & political groups | *French, Republican* |
| `WORK_OF_ART` | Titles of creative works | *Oppenheimer* |
| + 8 more | `LOC, FAC, TIME, CARDINAL, ORDINAL, PRODUCT, QUANTITY, LANGUAGE` | — |

---

## 📋 Key Findings

- **spaCy** achieves `F1 = 0.7511` and is **8.5× faster** than BERT (`29.5 ms` vs `252.3 ms`)  
- **BERT** achieves higher recall (`0.8033`) on its 4 core CoNLL types (PER, ORG, LOC, MISC)  
- Both models excel at `PERSON` (`F1 = 0.9756`) and `GPE` (`F1 = 0.9524`)  
- Specialized types (`AWARD`, `DISEASE`, `LAW`) require domain-specific fine-tuning  
- **Politics** domain yields the highest spaCy performance (`F1 = 0.941`)  
- **Legal** domain is the hardest for spaCy (`F1 = 0.522`) due to LAW/EVENT entities  

---

## 🛠️ Troubleshooting

| Error | Fix |
|-------|-----|
| `No module named 'spacy'` | `pip install spacy` |
| `Can't find model 'en_core_web_sm'` | `python3 -m spacy download en_core_web_sm` |
| `tokenizers>=0.20,<0.21 is required` | `pip install tokenizers==0.20.3` |
| BERT download fails / offline | Script auto-falls back to CoNLL-2003 benchmark results |

---

## 📚 References

1. Devlin et al. (2019). *BERT: Pre-training of Deep Bidirectional Transformers.* NAACL-HLT.
2. Honnibal et al. (2020). *spaCy: Industrial-strength NLP in Python.* Zenodo.
3. Tjong Kim Sang & De Meulder (2003). *Introduction to CoNLL-2003 Shared Task.* CoNLL.
4. Wolf et al. (2020). *Transformers: State-of-the-Art NLP.* EMNLP System Demonstrations.

---

<div align="center">

**Made with ❤️ at Bahria University**  
*Natural Language Processing · 2026*

</div>
