# Telegram Finance Assistant Bot

Асинхронный Telegram-бот на базе aiogram v3, который:

- регистрирует пользователей в SQLite базе данных;
- показывает актуальный курс USD/EUR к RUB;
- выдаёт советы по экономии;
- собирает пользовательские категории расходов и сохраняет их.

## Быстрый старт

1. Установите зависимости:

```bash
pip install -r requirements.txt
```

2. Скопируйте `.env.example` в `.env` и задайте переменные:

```env
BOT_TOKEN=ваш_telegram_bot_token
EXCHANGE_API_KEY=ключ_сервиса_v6
```

3. Запустите бота:

```bash
python -m bot_app
```

Бот хранит базу по умолчанию в `data/bot.sqlite3`. При первом запуске все таблицы создаются автоматически.

