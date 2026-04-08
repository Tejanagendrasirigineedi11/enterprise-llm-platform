FROM python:3.10

WORKDIR /app

COPY . .

<<<<<<< HEAD
RUN pip install --no-cache-dir --timeout=300 --retries=5 -r requirements.txt

EXPOSE 8000

CMD ["uvicorn","api.main:app","--host","0.0.0.0","--port","8000"]
=======
RUN pip install --no-cache-dir -r requirements.txt

EXPOSE 8000

CMD ["uvicorn","api.main:app","--host","0.0.0.0","--port","8000"]
>>>>>>> c56bc468bffac61b560bdb9ff89c97d9dde99892
