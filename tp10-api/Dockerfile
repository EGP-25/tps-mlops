FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
# trusted-host : le conteneur ne fait pas confiance au certificat TLS de cette machine
RUN pip install --trusted-host pypi.org --trusted-host files.pythonhosted.org --no-cache-dir -r requirements.txt
COPY api/ ./api/
COPY models/ ./models/
# PRATIQUE 7 : un utilisateur sans privileges, jamais root
RUN useradd --create-home app
USER app
EXPOSE 8000
# PRATIQUE 3 : aucune cle dans l'image, elle est fournie au lancement
CMD ["uvicorn", "api.main_securisee:app", "--host", "0.0.0.0", "--port", "8000"]
