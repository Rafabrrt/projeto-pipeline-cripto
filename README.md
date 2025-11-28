\# Pipeline de Dados com Python + ELK



\## 📌 Objetivo

Coletar dados de criptomoedas (Bitcoin e Ethereum) usando Python e disponibilizar dashboards no Kibana via ELK Stack.



\## ⚙️ Arquitetura

API CoinGecko → Python → Filebeat → Logstash → Elasticsearch → Kibana



\## 🚀 Como executar

1\. Instale Docker e Docker Compose.

2\. Clone este repositório.

3\. Execute:

   ```bash

   docker-compose up --build

4\. Acesse Kibana em http://localhost:5601.

5\. Crie um Index Pattern chamado crypto-index.

6\. Monte dashboards com os dados coletados.



---



\- Você terá todos os arquivos \*\*preenchidos corretamente\*\*.  

\- Basta rodar `docker-compose up --build` e o pipeline estará funcionando.  

\- O Kibana mostrará dashboards com preços e volumes de BTC e ETH.  





