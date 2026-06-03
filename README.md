# Behavior model - Churn Predictor

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)

Este projeto foi desenvolvido para a minha aba de **Projetos de Dados / Backend** do meu portfólio. Trata-se de um simulador interativo em tempo real que aplica conceitos de **Modelos de Comportamento (Behavior Models)** e **Engenharia de Recursos (Feature Engineering)** para prever o risco de cancelamento (*Churn*) de utilizadores numa plataforma de streaming fictícia.

**Link para testar a aplicação em tempo real:** [Simulador](https://churnpredictor-smjdluebzqhih2uam76ufq.streamlit.app/)

---

## Sobre o Projeto e Arquitetura

O foco principal deste projeto é demonstrar como regras de negócio e dados comportamentais podem ser transformados em decisões automáticas de backend. O sistema foi estruturado utilizando o padrão de **Máquina de Estados (State Machine)**, dividindo o ciclo de vida do utilizador em três estados comportamentais:

1. **Ativo & Engajado:** Utilizadores com alta frequência de acessos e horas consumidas.
2. **Desengajado:** Sinais iniciais de perda de interesse (baixa frequência ou poucas horas de uso).
3. **Risco Crítico (Churn):** Comportamento severo de abandono ou acumulação de atritos no suporte.

### A Lógica do Score de Risco (Engenharia de Recursos)
Para calcular a probabilidade de Churn em tempo real, o algoritmo avalia o impacto de cada métrica através de pesos lógicos calibrados:

$$\text{Score de Risco} = (\text{Dias Sem Login} \times 3) - (\text{Minutos Assistidos} \times 0.1) + (\text{Reclamações} \times 15)$$

- **Fatores Penalizadores (+):** Dias sem login e reclamações no suporte aumentam o score.
- **Fator Atenuante (-):** O tempo de consumo reduz o score, indicando fidelidade.
- **Tratamento de Dados:** O score final é matematicamente limitado entre $0\%$ e $100\%$ para garantir a consistência estatística da interface.

---

## Tecnologias

- **Python 3.9+** (Linguagem core)
- **Streamlit** (Framework para construção de interfaces de dados e gerenciamento do servidor web)
- **Pandas & NumPy** (Estruturação e manipulação matemática das variáveis)
- **Streamlit Community Cloud** (Hospedagem e deploy contínuo da aplicação)
