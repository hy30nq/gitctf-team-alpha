FROM python:3.11-slim
WORKDIR /app
COPY . .
RUN mkdir -p /var/ctf && cp flag /var/ctf/flag 2>/dev/null || echo "no_flag" > /var/ctf/flag
EXPOSE 4000
CMD ["python3", "server.py"]
