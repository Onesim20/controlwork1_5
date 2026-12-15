# Blog API

REST API простого блога на Django + DRF (PostgreSQL, JWT, Swagger).

## Запуск
```bash
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env    
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Нужна база PostgreSQL (имя, пользователь и пароль из `.env`).

## Документация
- Swagger: `/api/docs/`
- ReDoc: `/api/redoc/`

## Аутентификация
JWT (`djangorestframework-simplejwt`). Токен: `POST /api/v1/auth/token/`,
дальше заголовок `Authorization: Bearer <access>`.

## Эндпоинты
| Метод | URL | Доступ |
|---|---|---|
| GET | /api/v1/posts/ | все (гости видят только опубликованные) |
| POST | /api/v1/posts/ | авторизованные |
| GET | /api/v1/posts/{id}/ | все |
| PUT/PATCH/DELETE | /api/v1/posts/{id}/ | только автор |
| GET/POST | /api/v1/posts/{id}/comments/ | чтение всем, POST авторизованным |
| GET/PUT/PATCH/DELETE | /api/v1/comments/{id}/ | чтение всем, изменение только автору |

## Принятые решения
- Пост по умолчанию не опубликован (`is_published=False`); автор публикует его через PUT/PATCH. Автор видит и свои черновики.
- Комментарий по умолчанию не одобрен (`is_approved=False`); одобряет модератор в админке. В списке показываются одобренные комментарии и собственные комментарии пользователя.
- Пагинация: по 10 записей на страницу (`?page=2`).