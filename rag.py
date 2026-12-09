"""Tiny dependency-free RAG retriever (BM25) over the markdown knowledge base."""
import math
import re
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

STOP = set("a an the of and or to in is are was for on with as by it this that be at from what how why do does".split())


def tokenize(text: str):
    return [t for t in re.findall(r"[a-z0-9\+\#]+", text.lower()) if t not in STOP]


@dataclass
class Entry:
    id: str
    topic: str
    question: str
    difficulty: str
    keywords: list
    answer: str
    source: str = ""
    tokens: list = field(default_factory=list, repr=False)


def load_kb(kb_dir) -> list:
    entries = []
    for path in sorted(Path(kb_dir).glob("*.md")):
        topic = path.stem
        text = path.read_text(encoding="utf-8")
        for block in re.split(r"^## Q:", text, flags=re.M)[1:]:
            lines = block.strip().splitlines()
            question = lines[0].strip()
            meta, answer = {}, ""
            for ln in lines[1:]:
                if ln.startswith("- ") and ":" in ln:
                    k, v = ln[2:].split(":", 1)
                    meta[k.strip()] = v.strip()
                elif ln.startswith("**Model answer:**"):
                    answer = ln.replace("**Model answer:**", "").strip()
            kws = [k.strip() for k in meta.get("keywords", "").split(",") if k.strip()]
            e = Entry(id=meta.get("id", f"{topic}-{len(entries)}"), topic=topic, question=question,
                      difficulty=meta.get("difficulty", "medium"), keywords=kws, answer=answer,
                      source=f"knowledge_base/{path.name}#{meta.get('id', '')}")
            e.tokens = tokenize(question + " " + " ".join(kws) * 2 + " " + answer)
            entries.append(e)
    return entries


class Retriever:
    def __init__(self, entries, k1=1.5, b=0.75):
        self.entries = entries
        self.by_id = {e.id: e for e in entries}
        self.k1, self.b = k1, b
        self.avgdl = sum(len(e.tokens) for e in entries) / max(1, len(entries))
        df = Counter()
        for e in entries:
            df.update(set(e.tokens))
        n = len(entries)
        self.idf = {t: math.log(1 + (n - c + 0.5) / (c + 0.5)) for t, c in df.items()}

    def _score(self, q_tokens, e):
        tf = Counter(e.tokens)
        dl = len(e.tokens)
        s = 0.0
        for t in q_tokens:
            if t in tf:
                f = tf[t]
                s += self.idf.get(t, 0) * f * (self.k1 + 1) / (f + self.k1 * (1 - self.b + self.b * dl / self.avgdl))
        return s

    def search(self, query="", topic=None, difficulty=None, exclude=(), k=3):
        q = tokenize(query)
        pool = [e for e in self.entries if e.id not in set(exclude)
                and (topic is None or e.topic == topic)
                and (difficulty is None or e.difficulty == difficulty)]
        scored = sorted(pool, key=lambda e: (-self._score(q, e), e.id))
        return scored[:k]

    def get(self, entry_id):
        return self.by_id.get(entry_id)
