# -*- coding: utf-8 -*-
"""CSV helpers for lab scripts. Python 2.7."""
import csv
import codecs

def read_rows(path, delimiter=",", encoding="utf-8"):
    """Read a CSV into a list of dicts (header row)."""
    with codecs.open(path, "rb", encoding) as f:
        return list(csv.DictReader(f, delimiter=delimiter))

def write_rows(path, rows, fieldnames, encoding="utf-8"):
    """Write list-of-dicts back to CSV. Missing keys -> ''."""
    with codecs.open(path, "wb", encoding) as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        for r in rows:
            w.writerow(r)

def pluck(rows, key):
    """[r[key] for r in rows if key in r]"""
    out = []
    for r in rows:
        if key in r:
            out.append(r[key])
    return out

def group_by(rows, key):
    out = {}
    for r in rows:
        k = r.get(key, "__none__")
        out.setdefault(k, []).append(r)
    return out

def to_int(v, default=0):
    try:
        return int(v)
    except (TypeError, ValueError):
        return default

def to_float(v, default=0.0):
    try:
        return float(v)
    except (TypeError, ValueError):
        return default
