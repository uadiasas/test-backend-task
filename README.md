# test-backend-task

Backend: Django REST Framework + PostgreSQL. Реализована собственная система аутентификации (токены) и разграничения доступа на основе ролей/ресурсов/действий.

## Схема доступа
- `User` — учетная запись пользователя.
- `SessionToken` — токен сессии (генерируется при логине, отзывается при логауте/удалении).
- `Role` — роль.
- `Resource` — ресурс бизнес-домена.
- `Action` — действие (read/write/delete/manage).
- `Permission` — связка `Role + Resource + Action`.
- `UserRole` — назначение роли пользователю.

Правило проверки доступа: пользователь -> роли -> permissions. Для запроса должен существовать `Permission` на требуемую пару `resource/action`. Если токен не передан или невалиден — 401. Если токен валиден, но нет разрешения — 403.

## Быстрый старт
1. Установить зависимости:

```bash
pip install -r requirements.txt
```

2. Настроить переменные окружения (пример в `.env.example`).

3. Миграции и сиды:

```bash
python manage.py makemigrations
python manage.py migrate
python manage.py seed_data
```

4. Запуск:

```bash
python manage.py runserver
```

## Демо-пользователи
После `seed_data`:
- `admin@example.com` / `Admin123!` — роль `admin`
- `user@example.com` / `User123!` — роль `reader`

## Авторизация
Токен передается в заголовке:

```
Authorization: Token <session_token>
```

## API
### Аутентификация/профиль
- `POST /api/auth/register/` — регистрация
- `POST /api/auth/login/` — логин (возвращает токен)
- `POST /api/auth/logout/` — логаут
- `GET /api/users/me/` — профиль
- `PUT /api/users/me/` — обновление профиля
- `DELETE /api/users/me/` — мягкое удаление (is_active=False)

### Управление доступом (только роль `admin`)
- `GET/POST /api/admin/roles/`
- `GET/POST /api/admin/resources/`
- `GET/POST /api/admin/actions/`
- `GET/POST /api/admin/permissions/`
- `GET/POST /api/admin/user-roles/`

### Mock-ресурсы
- `GET /api/mock/documents/` — требуется `documents:read`
- `POST /api/mock/documents/create/` — требуется `documents:write`
- `GET /api/mock/reports/` — требуется `reports:read`
