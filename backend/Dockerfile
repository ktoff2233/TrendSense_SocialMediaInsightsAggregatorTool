# Use official Python image
FROM python:3.12

WORKDIR /app

# Copy the requirements file and install dependencies
COPY requirements.txt .  
RUN pip install --no-cache-dir -r requirements.txt

# Copy everything from the root of the project into the container
COPY ./backend/ .
COPY large_language_models /app/large_language_models
COPY scraping /app/scraping

EXPOSE 8000

CMD ["uvicorn", "server:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]
