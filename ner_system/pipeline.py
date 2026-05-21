"""
Core NER pipeline supporting spaCy and HuggingFace Transformer models.
"""

import time
import spacy
from transformers import pipeline, AutoTokenizer, AutoModelForTokenClassification
from typing import List, Dict, Tuple, Optional


ENTITY_COLORS = {
    "PERSON": "#AED6F1",
    "ORG": "#A9DFBF",
    "GPE": "#F9E79F",
    "LOC": "#FADBD8",
    "DATE": "#D7BDE2",
    "TIME": "#FDEBD0",
    "MONEY": "#A2D9CE",
    "PERCENT": "#F0B27A",
    "PRODUCT": "#85C1E9",
    "EVENT": "#F1948A",
    "WORK_OF_ART": "#C39BD3",
    "LAW": "#76D7C4",
    "NORP": "#F7DC6F",
    "FAC": "#A9CCE3",
    "CARDINAL": "#CCD1D1",
    "ORDINAL": "#D5DBDB",
    "QUANTITY": "#AAB7B8",
    "LANGUAGE": "#BFC9CA",
}


class SpacyNERModel:
    """Wrapper around spaCy's NER pipeline."""

    def __init__(self, model_name: str = "en_core_web_sm"):
        self.model_name = model_name
        self.nlp = spacy.load(model_name)
        self._load_time = None

    def predict(self, text: str) -> List[Dict]:
        start = time.time()
        doc = self.nlp(text)
        elapsed = time.time() - start
        entities = []
        for ent in doc.ents:
            entities.append({
                "text": ent.text,
                "label": ent.label_,
                "start": ent.start_char,
                "end": ent.end_char,
                "score": 1.0,
                "inference_time_ms": elapsed * 1000,
            })
        return entities, elapsed * 1000

    def predict_batch(self, texts: List[str]) -> List[Tuple[List[Dict], float]]:
        results = []
        for text in texts:
            ents, t = self.predict(text)
            results.append((ents, t))
        return results


class HuggingFaceNERModel:
    """Wrapper around HuggingFace token-classification pipelines."""

    def __init__(self, model_name: str = "dslim/bert-base-NER"):
        self.model_name = model_name
        self._pipe = None

    def _load(self):
        if self._pipe is None:
            self._pipe = pipeline(
                "ner",
                model=self.model_name,
                aggregation_strategy="simple",
            )

    def predict(self, text: str) -> Tuple[List[Dict], float]:
        self._load()
        start = time.time()
        raw = self._pipe(text)
        elapsed = time.time() - start
        entities = []
        for ent in raw:
            entities.append({
                "text": ent["word"],
                "label": ent["entity_group"],
                "start": ent["start"],
                "end": ent["end"],
                "score": round(float(ent["score"]), 4),
                "inference_time_ms": elapsed * 1000,
            })
        return entities, elapsed * 1000

    def predict_batch(self, texts: List[str]) -> List[Tuple[List[Dict], float]]:
        self._load()
        results = []
        for text in texts:
            ents, t = self.predict(text)
            results.append((ents, t))
        return results


class NERPipeline:
    """
    Unified NER pipeline that runs one or more models and merges/compares results.
    """

    def __init__(self, models: Optional[List] = None):
        if models is None:
            self.models = {"spacy_sm": SpacyNERModel("en_core_web_sm")}
        else:
            self.models = models

    def run(self, text: str) -> Dict:
        output = {"text": text, "models": {}}
        for name, model in self.models.items():
            entities, ms = model.predict(text)
            output["models"][name] = {
                "entities": entities,
                "inference_ms": round(ms, 2),
                "entity_count": len(entities),
            }
        return output

    def run_batch(self, documents: List[Dict]) -> List[Dict]:
        results = []
        for doc in documents:
            result = self.run(doc["text"])
            result["doc_id"] = doc.get("id", "unknown")
            result["domain"] = doc.get("domain", "")
            results.append(result)
        return results
