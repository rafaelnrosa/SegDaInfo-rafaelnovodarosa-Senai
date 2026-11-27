# Roteiro do vídeo — até 5 minutos

## 0:00 a 0:35 — Apresentação

"Meu nome é **[nome]** e este projeto apresenta a análise de segurança da Cleithulhu Tech, uma startup de entregas de pescados exóticos e suprimentos náuticos."

Apresente o objetivo: identificar riscos, proteger dados e definir uma resposta a incidentes.

## 0:35 a 1:30 — Ativos e Tríade CIA

Apresente três ativos:

1. Cadastro de clientes.
2. Dados Pix e tokens de pagamento.
3. Credenciais e configurações.

Explique como cada ativo é afetado pela confidencialidade, integridade e disponibilidade.

## 1:30 a 2:30 — Ameaças e controles

Apresente:

- Vazamento de credencial no repositório.
- Roubo de conta e credential stuffing.
- Possibilidade de SQL injection.

Explique MFA, menor privilégio, gestão de segredos e consultas parametrizadas.

## 2:30 a 3:25 — Evidência prática 1

Mostre o arquivo `.gitignore` e execute no terminal:

```powershell
git check-ignore -v demonstracoes/.env
git check-ignore -v demonstracoes/chaves/acesso.pem
```

Explique que os arquivos ficam fora do controle de versão.

## 3:25 a 4:15 — Evidência prática 2

Execute:

```powershell
cd demonstracoes
python sanitizacao_sql.py
python -m unittest -v teste_sanitizacao_sql.py
```

Mostre que a entrada maliciosa não retorna todos os clientes na consulta segura.

## 4:15 a 4:45 — Resposta a incidentes e política

Apresente as três regras práticas e o resumo de identificação, contenção e recuperação.

## 4:45 a 5:00 — Conclusão

Encerre mencionando que os controles priorizam dados sensíveis, reduzem privilégios e permitem reação rápida.
