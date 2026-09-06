# Adobe Experience Manager Assets Connector — Auth & Credentials Standard

**Compliance:** AUTH_AND_CREDENTIALS_STANDARD.md (B1–B10)

## Схема аутентификации
- **Метод:** Adobe IMS OAuth 2.0 / Basic Auth / Bearer Token
- **Хранение:** Секреты сохраняются изолированно в хранилище секретов платформы Imperal.
- **Валидация:** При сохранении ключа выполняется тестовый запрос `GET /api/assets.json`.
- **Отключение:** Удаление локальных ключей без воздействия на аккаунт вендора.
