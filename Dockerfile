FROM nginx:alpine

# Static app plus the bundled Devanagari font used for Hindi and Marathi text.
COPY index.html /usr/share/nginx/html/index.html
COPY assets/ /usr/share/nginx/html/assets/
COPY nginx.conf /etc/nginx/nginx.conf

EXPOSE 3000
