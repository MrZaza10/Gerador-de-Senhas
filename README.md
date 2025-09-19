# Gerador de Senhas - API com FastAPI 🔑

Projeto simples em Python usando FastAPI para gerar senhas seguras via API.

---

## 🚀 Como rodar

1. Clone o repositório
```bash
git clone https://github.com/SEU_USUARIO/Gerador_senhas_api.git
cd Gerador_senhas_api

2. Crie um ambiente virtual (opcional, mas recomendado)
python3 -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows

3. Instale as dependências
pip install -r requirements.txt

4. Inicie o servidor
uvicorn main:app --reload

5. Teste no navegador:
http://127.0.0.1:8000/senha → gera uma senha aleatória
http://127.0.0.1:8000/docs → abre a interface do Swagger UI

6. Resposta de exemplo
{
  "senha_gerada": "a7!Kz#P9"
}

7. 🛠️ Tecnologias
- Python 3.10+
- FastAPI
- Uvicorn