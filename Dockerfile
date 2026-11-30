FROM nginx:alpine

# The app is a single self-contained HTML/CSS/JS file.
COPY index.html /usr/share/nginx/html/index.html
COPY nginx.conf /etc/nginx/nginx.conf

EXPOSE 3000
