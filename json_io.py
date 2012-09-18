# -*- coding: utf-8 -*-
"""JSON read/write with sane defaults. Python 2.7."""
import json
import codecs

def encode(data, pretty=False):
    if pretty:
        return json.dumps(data, indent=2, sort_keys=True,
                           ensure_ascii=False)
    return json.dumps(data, sort_keys=True,
                       ensure_ascii=False)

def decode(text):
    return json.loads(text)

def write(path, data, pretty=True, encoding="utf-8"):
    with codecs.open(path, "wb", encoding) as f:
        f.write(encode(data, pretty))

def read(path, encoding="utf-8"):
    with codecs.open(path, "rb", encoding) as f:
        return decode(f.read())
