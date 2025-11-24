# Базовый образ
FROM python:3.11-slim

# Рабочая папка (WORKDIR)
WORKDIR /app

# Копируем зависимости и устанавливаем их
COPY requirements.txt requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# Копируем остальной код
COPY . .

# Команда запуска
CMD ["python", "bot.py"]