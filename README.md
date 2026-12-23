# Luma Market Web

This browser version of the personalized product recommendation project uses Flask, SQLite, HTML, CSS and JavaScript. Search, budget, category and interest filters rank a sample catalog. The cart is saved in the browser. Product pictures are illustrations.

## Run locally

Open a terminal in this folder and run:

```text
python -m pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000 in your browser.

## Publish on Render

1. Create a GitHub repository and upload the contents of this folder, including `templates` and `static`.
2. In Render, choose New > Web Service and connect the repository.
3. If the files are at the repository root, leave Root Directory blank. Otherwise set it to the folder containing `app.py`.
4. Use build command `pip install -r requirements.txt` and start command `gunicorn app:app`.
5. Select an available plan and deploy. Render will show the public URL when deployment succeeds.

The sample SQLite catalog is created at startup. On hosting with an ephemeral filesystem, changes to the database can disappear on restart. The cart is local to each browser and there is no checkout or account system.
