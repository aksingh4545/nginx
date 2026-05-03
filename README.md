# Nginx + Flask (Local Dev)

This project serves the frontend with Nginx and proxies API calls to Flask.

## What Nginx does here
![Nginx reverse proxy flow](nginx-working.png)
- Serves static files (HTML/CSS/JS) from the frontend folder.
- Forwards any request starting with /app/ to the Flask server.
- Lets the browser use one base URL (http://localhost:8080).

## Your current URLs

- Frontend: http://localhost:8080/
- API via Nginx: http://localhost:8080/app/notes
- API direct (Flask): http://127.0.0.1:5000/app/notes

If you want to hide the backend URL from the browser, use the Nginx URL.

## Folder layout

- frontend/ -> static site
- Flask/ -> Flask app (app.py)
- nginx/ -> Nginx binaries and config

## Nginx config (what matters)

In nginx/conf/nginx.conf:

- Static files:
  ```nginx
  location / {
      root   C:/Users/ACER/Desktop/Nginx/frontend;
      index  index.html index.htm;
  }
  ```

- API proxy:
  ```nginx
  location /app/ {
      proxy_pass http://127.0.0.1:5000;
      proxy_set_header Host $host;
      proxy_set_header X-Real-IP $remote_addr;
      proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
      proxy_set_header X-Forwarded-Proto $scheme;
  }
  ```

## How to run (step-by-step)

1) Start Flask (backend)

```
C:/Users/ACER/Desktop/Nginx/.venv/Scripts/python.exe Flask/app.py
```

2) Start Nginx (frontend + proxy)

cd C:/Users/ACER/Desktop/Nginx/nginx
```
./nginx.exe
```

3) Open the app

- http://localhost:8080/

## How to stop or reload Nginx

From C:/Users/ACER/Desktop/Nginx/nginx:

- Stop:
  ```
  ./nginx.exe -s quit
  ```

- Reload config after changes:
  ```
  ./nginx.exe -s reload
  ```

## Common confusions cleared

- "Why do I still see :5000?"
  You can still access Flask directly, but your frontend should call /app/notes
  so the browser uses Nginx at :8080.

- "Is :5000 hidden now?"
  It is not public on the internet if Flask binds to 127.0.0.1. It is still
  reachable locally. Use Nginx URL in the browser to keep a single base URL.

- "Why not use :80?"
  Port 80 is blocked by another service (PID 4) or needs admin rights, so
  we use 8080 for local dev.

## Troubleshooting

- Nginx fails to start: run from the nginx folder, or use -p and -c flags.
- Frontend loads but API fails: confirm Flask is running on port 5000.
- Changes not showing: reload Nginx and hard refresh your browser.
