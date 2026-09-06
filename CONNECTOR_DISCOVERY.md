# Adobe Experience Manager Assets Connector — Discovery

**Vendor:** Adobe Experience Manager Assets (https://business.adobe.com/products/experience-manager/assets/aem-assets.html)  
**API Base URL:** `https://<aem-host>/api/assets`  
**Authentication:** Adobe IMS OAuth 2.0 / Basic Auth / Bearer Token

## Архитектура API
- **Ключевые сущности:** иерархия папок и ассетов (/api/assets/*), схемы метаданных XMP, рендишены, теги Adobe Smart Content
- **Формат обмена данными:** JSON / HTTPS REST.
- **Обработка ошибок:** Стандартные HTTP-коды (400, 401, 403, 404, 429, 500) с типизацией ответа.
- **Тестовая точка проверки подключения:** `GET /api/assets.json`.
