FROM python:3.10-slim

# System dependencies for TensorFlow and image processing
RUN apt-get update && apt-get install -y --no-install-recommends \
    libgl1-mesa-glx \
    libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /code

# Install Python dependencies
COPY ./requirements.txt /code/requirements.txt
RUN pip install --no-cache-dir --upgrade -r /code/requirements.txt

# Create non-root user (HuggingFace Spaces requirement)
RUN useradd -m -u 1000 user
USER user
ENV HOME=/home/user \
    PATH=/home/user/.local/bin:$PATH

WORKDIR $HOME/app

# Copy project files
COPY --chown=user . $HOME/app

# Create upload directory
RUN mkdir -p $HOME/app/Main/uploadimages

# HuggingFace Spaces REQUIRES port 7860
EXPOSE 7860

CMD ["python", "Main/app.py"]
