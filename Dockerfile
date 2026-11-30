FROM python:3.13-slim
RUN pip install Flask
COPY . /app
WORKDIR /app
ENTRYPOINT ["python"]
CMD ["app.py"]