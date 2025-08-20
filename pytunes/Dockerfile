FROM python:3.11
WORKDIR /app
COPY ./requirements/requirements.txt .
RUN pip install -r requirements.txt

COPY . .
COPY api/fixtures/ ./api/fixtures/

COPY entrypoint.sh .
RUN sed -i 's/\r$//g' ./entrypoint.sh
RUN chmod +x ./entrypoint.sh
ENTRYPOINT ["./entrypoint.sh"]
CMD ["gunicorn", "--bind", "0.0.0.0:9000", "pytunes.wsgi"] 
