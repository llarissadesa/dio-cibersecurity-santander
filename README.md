# 🛡️ Bootcamp Cibersegurança — Projetos Práticos com Agente de IA

> **Boas-vindas!** Este repositório reúne os projetos práticos desenvolvidos no bootcamp de Cibersegurança com apoio do **Hermes Agent**, focados em **AppSec**, **Blue Team** e automação defensiva.
> Use o índice abaixo ou clique nas setinhas (`▶`) para abrir e fechar cada projeto.

---

## Índice de Projetos

| Projeto | Tema | Tópicos Chave | Atalho |
| :--- | :--- | :--- | :--- |
| **Projeto 1** | **DIO Agent — Mentor AppSec & Skill de Vulnerabilidades** | SQL Injection, MITRE ATT&CK, Tríade CIA, Skill | [Ver Projeto](#projeto-1-dio-agent---mentor-appsec--skill-de-vulnerabilidades) |
| **Projeto 2** | **Simulação de Ransomware e Keylogger em Python (Cenário Hospitalar)** | Ransomware, Fernet, Keylogger, pynput, Blue Team, LGPD | [Ver Projeto](#projeto-2-simulação-de-ransomware-e-keylogger-em-python-cenário-hospitalar) |
| **Projeto 3** | *Em breve* | A definir | *Aguardando etapa* |

---

## Projeto 1: DIO Agent — Mentor AppSec & Skill de Vulnerabilidades

`Tópicos` `AppSec` `SQL Injection` `MITRE ATT&CK` `Tríade CIA` `Hermes Agent`

<details>
<summary><strong>Ver Investigação Completa, Arquivos e Evidências</strong></summary>

### 1. Cenário e Objetivo
Configuração e evolução do **DIO Agent** no **Hermes Agent** para atuar de forma educativa e defensiva em **Segurança da Informação**, investigando o contexto do ambiente antes de sugerir comandos, classificando risco (Impacto, Probabilidade e Severidade), mapeando falhas na **Tríade CIA** e no **MITRE ATT&CK**, e corrigindo vulnerabilidade de **SQL Injection** no `app.py`.

### 2. Arquivos Criados e Configurados

| Arquivo / Pasta | Função no Projeto |
| :--- | :--- |
| `AGENTS.md` | Registro da skill `vulnerability-analysis` na tabela principal do agente |
| `app.py` | Aplicação Python analisada e corrigida contra SQL Injection com consultas parametrizadas |
| `agent/persona.md` | Especialização da personalidade do mentor em AppSec e Blue Team |
| `agent/knowledge/security-basics.md` | Base teórica sobre vulnerabilidade, ameaça, risco e Tríade CIA |
| `skills/vulnerability-analysis/SKILL.md` | Roteiro obrigatório de análise de contexto, classificação de risco e MITRE ATT&CK |
| `prints/` | Evidências visuais dos testes de análise, correção e validação |

### 3. Evidências dos Testes

#### Análise e Correção de SQL Injection (`app.py`)

**1. Pedido de Análise**
![Pedido de análise](prints/01-pedido-analise-vulnerabilidade.png.png)

**2. Correção aplicada (Patch)**
![Patch de correção](prints/02-correcao-codigo.png.png)

**3. Pedido de validação**
![Pedido de validação](prints/03-pedido-validacao.png.png)

**4. Confirmação de mitigação**
![Código validado](prints/04-validacao-seguro.png.png)

#### Revisão da Skill (`SKILL.md`) e Cenário Servidor Ubuntu

**5. Revisão da Skill — Parte 1**
![Revisão da Skill 1](prints/05-revisao-skills-1.png.png)

**5. Revisão da Skill — Parte 2**
![Revisão da Skill 2](prints/05-revisao-skills-2.png.png)

**6. Cenário Servidor Ubuntu — Parte 1**
![Servidor Ubuntu 1](prints/06-cenario-servidor-ubuntu-1.png.png)

**6. Cenário Servidor Ubuntu — Parte 2**
![Servidor Ubuntu 2](prints/06-cenario-servidor-ubuntu-2.png.png)

</details>

[^ Voltar ao topo](#dio-cibersecurity-santander)

---

## Projeto 2: Simulação de Ransomware e Keylogger em Python (Cenário Hospitalar)

`Tópicos` `Ransomware` `Fernet` `Keylogger` `pynput` `Blue Team` `LGPD`

<details>
<summary><strong>Ver Simulação Completa, Arquivos, Defesa e Evidências</strong></summary>

> ⚠️ **Aviso Legal e Ético:** Simulação educacional executada em diretório isolado (`C:\lab-malware-python`) com exclusão de laboratório configurada e **dados 100% fictícios** (prontuários e exames simulados). Nenhum dado real de pacientes ou credenciais verdadeiras foi utilizado.

### 1. Cenário e Objetivo
Simular em ambiente controlado o comportamento de um **ransomware** com criptografia simétrica (`Fernet`) e de um **keylogger** com `pynput` aplicados a um cenário fictício de registros hospitalares, avaliando impactos na **Tríade CIA** e na **LGPD** e estruturando contramedidas de **Blue Team**.

### 2. Arquivos Criados e Estrutura

| Arquivo / Pasta | Função no Projeto |
| :--- | :--- |
| `ransomware.py` | Gera `chave.key`, criptografa os arquivos fictícios em `arquivos_teste/` via `Fernet` e cria `LEIA_ME_RESGATE.txt` |
| `descriptografar.py` | Utiliza `chave.key` para restaurar os arquivos fictícios criptografados ao conteúdo original |
| `keylogger.py` | Registra teclas de teste em `log_teclas.txt` via `pynput` e encerra a execução ao pressionar `ESC` |
| `arquivos_teste/` | Pasta isolada com arquivos fictícios de prontuários e exames laboratoriais |
| `prints/` | Capturas de tela das etapas de execução e validação |

### 3. Estratégias de Defesa (Blue Team — Ambiente Hospitalar)
Em hospitais e clínicas, a indisponibilidade de prontuários ou exames impacta diretamente o atendimento e envolve dados pessoais sensíveis (**LGPD**). As principais defesas incluem:

* **Backups Offline e Imutáveis (Regra 3-2-1):** Permitem restaurar dados críticos sem pagar resgate e reduzem o tempo de inatividade assistencial.
* **Antivírus / EDR e Sandboxing:** Identificam alterações em massa de arquivos ou captura de teclado e permitem inspecionar amostras em ambiente isolado.
* **Controle de Acesso e Privilégio Mínimo:** Impede que contas comuns acessem ou modifiquem pastas sensíveis de prontuários e sistemas clínicos.
* **Segmentação de Rede e Firewall:** Isola áreas críticas da rede hospitalar e restringe comunicações não autorizadas.
* **MFA e Conscientização contra Phishing:** Reduzem o risco de infecção inicial e impedem o uso isolado de credenciais eventualmente capturadas.

### 4. Evidências dos Testes

**1. Arquivos fictícios antes da criptografia**
![Arquivos antes da criptografia](prints/01-ransomware-antes.png)

**2. Execução do `ransomware.py`, nota de resgate e arquivos criptografados**
![Arquivos criptografados](prints/02-ransomware-criptografado.png)

**3. Restauração dos arquivos com `descriptografar.py`**
![Arquivos restaurados](prints/03-ransomware-restaurado.png)

**4. Execução controlada do `keylogger.py` (encerramento via `ESC`)**
![Execução do keylogger](prints/04-keylogger-teste.png)

**5. Registro das teclas de teste em `log_teclas.txt`**
![Log do keylogger](prints/05-keylogger-log.png)

</details>

[^ Voltar ao topo](#dio-cibersecurity-santander)

---

## Projeto 3: Em Breve

`Tópicos` `Em Breve`

<details>
<summary><strong>Ver Detalhes do Projeto 3</strong></summary>

Conteúdo será adicionado na terceira etapa do bootcamp.

</details>

[^ Voltar ao topo](#dio-cibersecurity-santander)
