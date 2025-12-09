FROM redis:7.0.9-alpine
MAINTAINER Nho Luong <luongutnho@hotmail.com>
COPY docker_images/redis/redis.conf /etc/redis/redis.conf

CMD [ "redis-server", "/etc/redis/redis.conf" ]