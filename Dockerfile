ARG PYTHON_VERSION=latest
FROM python:${PYTHON_VERSION}

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY --from=ollama/ollama /usr/bin/ollama /usr/bin/ollama

COPY setup.sh /root/setup.sh
RUN chmod +x /root/setup.sh

CMD ["ollama", "serve"]
