# Weather API

API REST desenvolvida em Python com FastAPI para extração de dados climáticos da API pública OpenWeather, armazenamento em banco de dados PostgreSQL e disponibilização dos dados via endpoints HTTP.

## Tecnologias utilizadas
- Python 3.11
- FastAPI
- PostgreSQL
- SQLAlchemy
- Docker e Docker Compose
- OpenWeather API

## Como executar o projeto

### Pré-requisitos
- Docker
- Docker Compose

### Configuração
Crie um arquivo `.env` na raiz do projeto com o conteúdo:

DATABASE_URL=postgresql://postgres:postgres@db:5432/weather
OPENWEATHER_API_KEY=SUA_API_KEY


### Execução
Na raiz do projeto, execute:

```bash
docker-compose up --build

http://localhost:8000

http://localhost:8000/docs
