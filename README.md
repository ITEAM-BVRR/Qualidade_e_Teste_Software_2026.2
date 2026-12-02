# 🧪 Laboratório Full Stack — Módulo 10: Testes e Qualidade de Software

**Instituição:** Instituto Tecnológico Educacional da Amazônia (ITEAM)  
**Curso:** Capacitação em Desenvolvimento Full Stack — Turma 04 (Noturno)  
**Professor:** Esp. Bruno Ramalho dos Santos  
**Período:** 27/11/2026 a 03/12/2026 (20 Horas)
..
---

## 🚀 Como Iniciar seu Laboratório no GitHub Codespaces

1. Clique no botão verde **`<> Code`** no topo direito deste repositório.
2. Selecione a aba **`Codespaces`**.
3. Clique em **`Create codespace on main`**.
4. Aguarde a inicialização automática do contêiner. Todas as ferramentas (`Python 3.12`, `pytest`, `SQLite`, `FastAPI` e `Selenium Headless`) já estarão pré-instaladas!

---

## 📂 Mapa dos Laboratórios Práticos por Aula

| Pasta do Laboratório | Aula / Data | Foco Técnico e Missão Prática |
| :--- | :--- | :--- |
| 📁 **`/lab01_qualidade`** | **Aula 01** (27/11) | Auditoria de Eficiência e Manutenibilidade (Refatoração $O(N^2) \rightarrow O(N)$ em `performance.py`). |
| 📁 **`/lab02_fundamentos`** | **Aula 02** (30/11) | Caça ao Erro/Defeito/Falha, eliminação de Código Morto e Análise de Valor Limite no PIX (`validador_pix.py`). |
| 📁 **`/lab03_unidade_mocks`** | **Aula 03** (01/12) | Testes de Unidade com `pytest`, Padrão AAA (`calculadora_desconto.py`) e Isolamento com Mocks (`servico_pagamento.py`). |
| 📁 **`/lab04_integracao_sistema`** | **Aula 04** (02/12) | Testes de Integração real com banco `SQLite` (`catalogo_db.py`), Prevenção de Regressão e Critérios BDD. |
| 📁 **`/lab05_automacao_cicd`** | **Aula 05** (03/12) | Automação de Contrato de API REST (`FastAPI`), UI Headless (`Selenium`) e Pipeline CI/CD no GitHub Actions. |

---

## 💻 Comandos Rápidos no Terminal

* **Rodar todos os testes do repositório:**
  ```bash
  pytest
  ```

* **Rodar os testes de uma aula específica (ex: Aula 03):**
  ```bash
  pytest lab03_unidade_mocks/
  ```

* **Verificar a cobertura de código (Caixa Branca):**
  ```bash
  pytest --cov=.
  ```
