FROM python:3.12-slim

# create non-root user
RUN useradd --create-home --uid 1000 appuser

WORKDIR /app

# dependencies
COPY web/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# app code
COPY web/ .

# COM is unavailable in container: sim mode
ENV DATA_SOURCE=sim

# set non-root user
USER appuser

# open port
EXPOSE 5000
CMD [ "python", "app.py" ]