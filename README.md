# Kiosk Price Finder (Static)

This is now a pure static website for GitHub Pages.

No Flask, no server database, no backend hosting.  
All product data is read directly from `products.csv` in the browser.

## Files used by static site

- `index.html`
- `styles.css`
- `app.js`
- `products.csv`

## Data format

Use this header in `products.csv`:

```csv
product_name,quantity,unit,price,pfand
```

Example:

```csv
Becks dose,0.5,liter,1.95,0.25
Bitburger fl,0.5,liter,1.32,0.08
```

The UI calculates total as `price + pfand`.

## Local preview

Because browsers block `fetch()` from `file://`, run a tiny local server:

```bash
python -m http.server 8000
```

Open [http://127.0.0.1:8000](http://127.0.0.1:8000).

## Push to GitHub

Run in project folder:

```bash
git add .
git commit -m "Create static kiosk price search site"
git branch -M main
git remote add origin https://github.com/<your-username>/<repo-name>.git
git push -u origin main
```

## Enable GitHub Pages

1. Open your GitHub repo
2. Go to **Settings -> Pages**
3. Under **Build and deployment**
   - **Source**: `Deploy from a branch`
   - **Branch**: `main`
   - **Folder**: `/ (root)`
4. Save

Your site URL will be:

`https://<your-username>.github.io/<repo-name>/`
