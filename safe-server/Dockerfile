FROM python:3.10-slim

WORKDIR /server

COPY requirements.txt /server/
RUN pip install --no-cache-dir -r requirements.txt

COPY logger.py /server/

EXPOSE 9000

CMD ["python", "logger.py"]
