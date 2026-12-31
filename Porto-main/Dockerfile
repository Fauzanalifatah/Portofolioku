FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .
RUN adduser --disabled-password --gecos "" appuser \
    && mkdir -p /app/staticfiles \
        /app/media/site/blog \
        /app/media/site/profile \
        /app/media/site/articles \
        /app/media/site/background \
        /app/media/site/education \
        /app/media/site/music \
        /app/media/site/portfolio \
    && chown -R appuser:appuser /app

USER appuser

EXPOSE 8000

CMD ["sh", "-c", "python manage.py migrate --noinput && python manage.py collectstatic --noinput && gunicorn portfolio_site.wsgi:application --bind 0.0.0.0:8000"]
