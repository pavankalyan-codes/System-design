# System Design Flash Cards

A swipe-card game for learning system design, LLMs and RAG. Plain HTML and JavaScript, no build step, no dependencies.

## Features
- Swipe right for "Got it", left for "Again"
- Boss battles: multiple choice with 3 lives
- XP, ranks, daily quests, streaks, topic stars and badges
- Progress is stored in your browser (localStorage)

## Run it
```
python3 -m http.server
```
Then open http://localhost:8000. If you open `index.html` directly, choose `cards.json` when asked.

## Host it on GitHub Pages
In the repository settings, open **Pages**, choose "Deploy from a branch", then `main` and `/ (root)`.

## Add your own topics
Edit only `cards.json`. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License
[MIT](LICENSE)
