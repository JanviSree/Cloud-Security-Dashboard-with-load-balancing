FROM python:3.9-slim-bullseye

WORKDIR /usr/src/app

COPY . .

# Upgrade pip and install dependencies with longer timeout
RUN pip install --upgrade pip \
    && pip install --default-timeout=1000 --no-cache-dir -r requirements.txt \
    && pip install --no-cache-dir plotly

EXPOSE 8501

CMD ["streamlit", "run", "streamlit_app.py", "--server.port=8501", "--server.address=0.0.0.0"]
