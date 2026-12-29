# Contributing

New topics and cards go in `cards.json`. You do not need to change `index.html`.

## Add a topic
Add an object to the `topics` list:

```json
{
  "id": "search-systems",
  "name": "Search Systems",
  "icon": "🔎",
  "cards": [
    {
      "id": "search-systems-01",
      "question": "What is an inverted index?",
      "answer": "A map from each term to the documents that contain it."
    }
  ]
}
```

## Rules
- Every `id` must be unique across the file.
- Do not change or reuse an existing `id`: saved progress depends on it.
- `icon` is optional.
- Keep answers short, one to three sentences, and write them in your own words.
- Boss battles use other cards' answers as wrong options. With fewer than 4 cards in a topic, some come from other topics, which makes it easier.

## Before a pull request
```
python3 validate.py
```
The same check runs on every push and pull request.
