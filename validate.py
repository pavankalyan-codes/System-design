#!/usr/bin/env python3
"""Check cards.json before committing: python3 validate.py"""
import json
import sys


def main(path="cards.json"):
    try:
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
    except (OSError, ValueError) as e:
        return [f"{path}: {e}"]
    topics = data.get("topics") if isinstance(data, dict) else None
    if not isinstance(topics, list) or not topics:
        return ['"topics" must be a non-empty list']
    errors, seen = [], set()

    def check(item, fields, where):
        if not isinstance(item, dict):
            errors.append(f"{where}: must be an object")
            return False
        for field in fields:
            if not isinstance(item.get(field), str) or not item[field].strip():
                errors.append(f'{where}: "{field}" must be non-empty text')
        key = item.get("id")
        if isinstance(key, str):
            if key in seen:
                errors.append(f'{where}: duplicate id "{key}"')
            seen.add(key)
        return True

    for i, topic in enumerate(topics, 1):
        if not check(topic, ("id", "name"), f"topic {i}"):
            continue
        cards = topic.get("cards")
        if not isinstance(cards, list) or not cards:
            errors.append(f'topic {i}: "cards" must be a non-empty list')
            continue
        for j, card in enumerate(cards, 1):
            check(card, ("id", "question", "answer"), f"topic {i}, card {j}")
    return errors


if __name__ == "__main__":
    problems = main(*sys.argv[1:2])
    print("\n".join(problems) if problems else "cards.json is valid")
    sys.exit(1 if problems else 0)
