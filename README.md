Foi desenvolvido um dashboard no Grafana com três gráficos:

Vazão de requisições.
Taxa de erros HTTP (4xx e 5xx).
Latência média de resposta.



O usuário realiza requisições à API FastAPI. A aplicação registra logs com Loguru e disponibiliza métricas pelo endpoint /metrics. O Prometheus coleta essas métricas e o Grafana utiliza os dados para exibir o dashboard de observabilidade.



A API foi instrumentada com métricas e logs. O Prometheus coleta as métricas disponibilizadas pelo endpoint /metrics, enquanto o Loguru registra eventos durante a execução da aplicação.



As tecnologias utilizadas foram:

Python e FastAPI
Prometheus
Grafana
Loguru
Docker Compose


Painéis: https://few-rose-q0ppcbgy.edgeone.dev/
