FROM python:3.12-alpine

COPY ./requirements.txt /requirements.txt

WORKDIR /

RUN pip install -r requirements.txt

COPY . /

RUN adduser -S www

USER www

ENTRYPOINT [ "python3" ]

# В этом образе находится app2.py, а не app1.py.
CMD [ "app2.py" ]
