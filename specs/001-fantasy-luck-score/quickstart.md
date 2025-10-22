# Quickstart: Fantasy luck score

## 1. Prepare your data
- Format scores and matchups as CSV: `owner_id,week,points_scored,opponent_owner_id`
- Place CSV in `web/data/scores.csv`

## 2. Run the Python script
- Usage: `python/python/calc_luck.py --scores web/data/scores.csv --out web/data/luck.csv [--normalize]`
- Output: `web/data/luck.csv` and/or `web/data/luck.json`

## 3. Open the static page
- Open `web/index.html` in your browser (or deploy to GitHub Pages)
- Luck scores and charts will be displayed for each owner/week and season

## 4. Customize visuals
- Edit `web/assets/style.css` for colors/fonts
- Update chart logic in `web/js/chart.js` as needed

## 5. Run tests
- Python: `pytest python/tests/`
- JS: `npm test` in `web/` (if using Jest)
