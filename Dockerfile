FROM python:3.13
WORKDIR /app

COPY requirements.txt ./
RUN pip3 install --no-cache-dir -r  requirements.txt 

COPY app.py entrypoint.sh simulator.py /app/
EXPOSE 8080

RUN useradd app
USER app

ENTRYPOINT ["sh", "/app/entrypoint.sh"]