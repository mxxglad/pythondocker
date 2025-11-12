# Dockerfile
FROM python:3.12-slim
RUN mkdir /Hladkyi
WORKDIR /Hladkyi
COPY translator.py /Hladkyi/
RUN pip install googletrans==3.1.0a0
CMD ["python", "translator.py"]