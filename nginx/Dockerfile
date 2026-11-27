FROM nginx:alpine
RUN rm /etc/nginx/conf.d/default.conf
COPY nginx.conf /etc/nginx/conf.d/default.conf
# Обновлённая самоподписанная пара для localhost должна находиться в образе.
COPY www.example.com.crt /etc/nginx/www.example.com.crt
COPY www.example.com.key /etc/nginx/www.example.com.key
