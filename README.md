# Projeto de Segurança da Informação — Cleithulhu Tech

Github: https://github.com/rafaelnrosa/SegDaInfo-rafaelnovodarosa-Senai

Vídeo: https://drive.google.com/file/d/1ts8EvZHuee7saZxv6B9uha6ZFabL5iGI/view?usp=sharing 

Este trabalho apresenta uma análise de segurança da informação para a Cleithulhu Tech, uma startup fictícia de entregas rápidas de pescados exóticos e suprimentos náuticos. O cenário considera dados pessoais de clientes, informações relacionadas a pagamentos e fragilidades como credenciais compartilhadas, arquivos de configuração versionados e contas sem autenticação multifator.

## Objetivo

Identificar os ativos mais importantes e os riscos associados, propor medidas de proteção e demonstrar controles práticos. A análise relaciona os impactos à tríade CIA:

- **Confidencialidade:** impedir o acesso e a divulgação não autorizados.
- **Integridade:** evitar alterações indevidas nos dados e sistemas.
- **Disponibilidade:** manter os serviços e dados acessíveis quando necessários.

## O que o trabalho contempla

- Classificação de ativos como cadastros de clientes, dados Pix e credenciais.
- Análise de ameaças, incluindo vazamento de segredos, roubo de contas e injeção SQL.
- Recomendações como MFA, menor privilégio, gestão segura de segredos, consultas parametrizadas e backups 3-2-1.
- Política resumida com regras práticas para o trabalho dos desenvolvedores.
- Plano básico de resposta a incidentes, cobrindo identificação, contenção e recuperação.
- Exemplos práticos de proteção de arquivos sensíveis e de consultas SQL.

## Arquivos principais

- [`RELATORIO_SEGURANCA_CLEITHULHU.docx`](RELATORIO_SEGURANCA_CLEITHULHU.docx) — relatório técnico para leitura e entrega.
- [`RELATORIO_SEGURANCA_CLEITHULHU.md`](RELATORIO_SEGURANCA_CLEITHULHU.md) — versão em Markdown do relatório.
- [`ROTEIRO_VIDEO.md`](ROTEIRO_VIDEO.md) — roteiro detalhado para apresentar o trabalho e demonstrar os controles.
- [`demonstracoes/`](demonstracoes/) — exemplos executáveis e checklist de backup.

## Executar as demonstrações

É necessário ter Python 3 instalado. No terminal, a partir da pasta do repositório:

```powershell
git check-ignore --no-index -v demonstracoes/.env demonstracoes/chaves/acesso.pem
cd demonstracoes
python sanitizacao_sql.py
python -m unittest -v teste_sanitizacao_sql.py
```

O primeiro comando mostra quais regras do `.gitignore` impedem o versionamento dos arquivos de exemplo. A demonstração SQL compara uma consulta insegura com uma parametrizada; os testes confirmam que a consulta segura não retorna todos os registros para uma entrada maliciosa.

> Os exemplos são educacionais e utilizam dados fictícios em um banco SQLite em memória. Não contêm credenciais reais nem acessam serviços externos.
