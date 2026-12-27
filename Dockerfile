FROM python:3.12-slim
# The wheel is built by an earlier job and downloaded into dist/
COPY dist/*.whl /tmp/
RUN pip install --no-cache-dir /tmp/*.whl
ENTRYPOINT ["python", "-m", "rowcheck"]
CMD ["100", "100"]
