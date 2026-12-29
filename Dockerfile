FROM nginx:alpine

COPY . /usr/share/nginx/html

# El navegador revisa siempre si hay una version nueva (si no cambio, responde 304 y no la baja otra vez).
RUN echo 'add_header Cache-Control "no-cache" always;' > /etc/nginx/conf.d/cache.conf && nginx -t

EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]
