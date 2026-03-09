FROM python:3.14-slim

WORKDIR /factorial-app

COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

COPY factorial.py ./

# Use ENTRYPOINT so run-time arguments are passed as factorial input
#ENTRYPOINT ["python", "factorial.py"]
# Default argument (can be overridden by `docker run factorial-app 10`)
#CMD ["10"]
cmd ["python", "factorial.py", "10"]

