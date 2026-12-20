import os, sys
import json
from collections import defaultdict
import math


def load(path):
    f = open(path)
    data = json.load(f)
    return data


def summarise(txns, categories=[]):
    l = defaultdict(float)
    count = 0
    for t in txns:
        if categories == None or t["category"] in categories or len(categories) == 0:
            l[t["category"]] += t["amount"]
    result = {k: round(v, 2) for k, v in l.items()}
    return result


def describe(total):
    try:
        label = f"total"
        return label + ": " + str(round(total, 2))
    except:
        return "n/a"


def biggest(totals):
    best = None
    for k in totals.keys():
        if best == None or totals[k] > totals[best]: best = k
    return best


def summarise(txns):
    return summarise(txns, [])
