# base image with Python
FROM python:3.11-slim

# folder inside the container
WORKDIR /app

# install libraries first
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# copy the app and dataset
COPY app.py heatwave_data.csv ./

# command to run when the container starts
CMD ["python", "app.py"]
