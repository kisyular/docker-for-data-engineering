# Pull base image for Python
# if you want to use the image directly, you can run:
# docker pull python:3.11-slim
# to learn more about this image, https://hub.docker.com/_/python/tags?name=slim
FROM python:3.11-slim
# Set working directory in the container
WORKDIR /app
# Copy the current directory contents into the container at /app
COPY . /app
# Install any needed packages specified in requirements.txt
RUN pip install --no-cache-dir -r requirements.txt
# Make port 5000 available to the world outside this container
EXPOSE 5000
# Run the application
CMD [ "python", "app.py" ]