# Каталог исполнителей и их альбомов с песнями.

## Как запустить проект в контейнерах
Необходимо установить Docker на ваш компьютер
https://www.docker.com/products/docker-desktop/

Создать файл .env в соответствии с примером .env.example.

В корневом каталоге выполнить команду:

```
docker compose up -d
```

Наполнить базу данных записями:

```
docker compose exec backend python manage.py loaddata /app/api/fixtures/init_data.json
```

Для доступа в админку необходимо создать суперпользователя. Выполните команду и следуйте указаниям терминала:

```
docker compose exec backend python manage.py createsuperuser
```

## Swagger
По адресу http://localhost:9000/docs/ доступна спецификация API.