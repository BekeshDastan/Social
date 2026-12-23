# Social

Веб-приложение на React с API-шлюзом и пятью сервисами на Go. Пользователь сразу попадает в ленту после регистрации. Адрес почты обязателен, проверяется его формат и уникальность. Письмо при регистрации не отправляется. Для входа в ранее созданные аккаунты подтверждение почты тоже не требуется.

## Локальный запуск

Команды выполняются из корня проекта. Нужны Docker с Linux-контейнерами и Docker Compose с поддержкой `!override`. Для подписи токенов сервис пользователей читает `keys/private.pem` и `keys/public.pem`. При первом запуске без ключей создайте их командой `make keygen` с установленным OpenSSL. Существующие ключи нужно сохранить.

Для новой локальной установки при недоступном образе MinIO используйте дополнительный файл Compose с RustFS.

```sh
docker compose -f deploy/docker-compose.yml -f deploy/docker-compose.rustfs.yml up -d --build frontend mailhog
```

- [Регистрация](http://localhost:3000/register) открывает форму создания аккаунта.
- [MailHog](http://localhost:8025) показывает локальные письма восстановления пароля и подтверждения адреса по запросу.
- [Админка](http://localhost:3000/admin) доступна только для подтверждённого адреса из `ADMIN_EMAILS`. Список задаётся через запятую в окружении Compose. Ссылку для подтверждения можно запросить на [отдельной странице](http://localhost:3000/verify-email).

RustFS использует отдельный том `rustfs_data`. Файлы из тома `minio_data` автоматически не переносятся. Если уже используется MinIO и его образ доступен, оставьте только `-f deploy/docker-compose.yml` в командах запуска и остановки. Конфигурация рассчитана на локальную разработку. Для доступа извне требуются отдельные настройки портов, учётных данных и почтового сервера.

Остановка с сохранением томов выполняется командой

```sh
docker compose -f deploy/docker-compose.yml -f deploy/docker-compose.rustfs.yml down
```

## Проверка

Для запуска на хосте нужны Go 1.25 и Node.js 22 с npm. Для интеграционных тестов запустите Docker. При недоступном Docker часть тестов пропускается.

```sh
go test -count=1 -timeout 10m ./backend/user/... ./backend/post/... ./backend/chat/... ./backend/story/... ./backend/notification/... ./gateway/...
go vet ./backend/user/... ./backend/post/... ./backend/chat/... ./backend/story/... ./backend/notification/... ./gateway/...
npm --prefix frontend ci
npm --prefix frontend run build
```
