# Relatório Técnico de Segurança da Informação

## Cleithulhu Tech

**Projeto Avaliativo — Segurança da Informação**  
**Modalidade:** Projeto individual  
**Entrega:** Documento técnico e vídeo de até 5 minutos

---

## 1. Contextualização

A Cleithulhu Tech é uma plataforma de entregas rápidas de pescados exóticos e suprimentos náuticos. O sistema atende clientes, restaurantes parceiros e entregadores. Com o crescimento da operação, passaram a ser armazenados cadastro completo dos clientes, CPF, endereço físico, chaves Pix e tokens gerenciados por um gateway terceiro.

O projeto enfrenta problemas relevantes de segurança: credenciais mestras compartilhadas, arquivos de configuração versionados no repositório e acesso remoto sem MFA. Esses problemas podem causar vazamento de dados pessoais, fraude financeira, alteração indevida das informações e indisponibilidade da plataforma.

## 2. Objetivo

Mapear ativos críticos, ameaças, vulnerabilidades e riscos da plataforma; priorizar as medidas de proteção; estabelecer uma política enxuta para desenvolvimento; criar um plano básico de resposta a incidentes; e demonstrar pelo menos dois controles.

## 3. Inventário e classificação dos ativos

| Ativo | Informações sensíveis | Confidencialidade | Integridade | Disponibilidade |
|---|---|---|---|---|
| Cadastro de clientes | Nome, CPF e endereço físico | Crítica: exposição pode causar fraude e dano à privacidade | Alta: dados incorretos podem atingir entregas e cobranças | Alta: a operação depende dos cadastros |
| Dados Pix e tokens de pagamento | Chaves Pix e referência aos tokens do gateway | Crítica: pode facilitar fraude financeira | Crítica: alteração ou uso indevido prejudica pagamentos | Alta: falhas interrompem a operação comercial |
| Credenciais e arquivos de configuração | Senhas de banco, chaves AWS e arquivos `.env` | Crítica: acesso pode expor todos os ambientes | Crítica: credenciais permitem alterar dados e infraestrutura | Crítica: uso indevido pode derrubar ou bloquear sistemas |

### Avaliação do impacto

Os dados de clientes e os dados financeiros exigem os maiores níveis de proteção por serem informações pessoais e sensíveis. As credenciais são especialmente críticas porque podem comprometer simultaneamente a confidencialidade, a integridade e a disponibilidade dos sistemas.

## 4. Ameaças e vulnerabilidades

### Ameaça 1: vazamento de credenciais por repositório

**Cenário:** uma chave AWS ou senha de banco fica armazenada em um arquivo `.env` enviado ao GitHub.

**Vulnerabilidades:**
- Ausência de regras para impedir arquivos de configuração no versionamento.
- Credenciais mestras compartilhadas entre pessoas ou ambientes.
- Histórico do Git pode conservar versões antigas do segredo mesmo após sua exclusão.

**Risco:** acesso não autorizado à base de dados ou à infraestrutura, alteração de registros e indisponibilidade do serviço.

### Ameaça 2: roubo de conta e credential stuffing

**Cenário:** a senha de um desenvolvedor ou administrador é descoberta em vazamento externo e usada para acessar contas profissionais.

**Vulnerabilidades:**
- Uso de senha reutilizada ou fraca.
- Ausência de MFA em contas de desenvolvimento.
- Permissões excessivas e contas sem revisão periódica.

**Risco:** invasão ao repositório, publicação de código malicioso, acesso à nuvem e comprometimento da cadeia de entrega.

### Ameaça 3: injeção em rotas de API

**Cenário:** um atacante envia comandos maliciosos como parte de campos usados em consultas ao banco.

**Vulnerabilidades:**
- Construção de consultas por concatenação de texto.
- Validação insuficiente dos dados recebidos.
- Conta de banco com permissões excessivas.

**Risco:** vazamento, alteração ou exclusão indevida de dados.

## 5. Priorização dos riscos

| Prioridade | Risco | Probabilidade | Impacto | Justificativa |
|---|---|---|---|---|
| 1 | Vazamento de credenciais no Git | Alta | Crítico | Credenciais centralizadas podem abrir vários ativos |
| 2 | Roubo de conta sem MFA | Alta | Crítico | Permissões administrativas podem afetar toda a plataforma |
| 3 | Injeção em API | Média | Crítico | Pode acessar diretamente dados sensíveis |

## 6. Controles recomendados

### Controle 1: MFA e menor privilégio

O MFA deve ser exigido em contas do GitHub, portal da nuvem, banco de dados administrativo e serviços de pagamento. A combinação com o menor privilégio garante que cada pessoa receba somente as permissões necessárias.

**Justificativa:** mesmo que uma senha seja roubada, o MFA dificulta o acesso. Quando o acesso ocorre indevidamente, o menor privilégio limita o dano.

**Mapeamento para a CIA:** protege principalmente a confidencialidade e a integridade.

### Controle 2: defesa em profundidade para gestão de segredos

Credenciais não devem ficar em código ou repositórios. Deve-se usar `.gitignore`, varredura de históricos e um gerenciador de segredos ou cofre da nuvem. Arquivos versionados devem ser removidos e as chaves devem ser rotacionadas.

**Justificativa:** essa medida reduz vazamentos acidentais e impede que um único erro revele todos os ambientes.

**Mapeamento para a CIA:** protege confidencialidade, integridade e disponibilidade.

### Controle 3: consultas parametrizadas e validação de entradas

Rotas de API devem validar tipos e tamanhos dos dados e utilizar parâmetros vinculados às consultas SQL.

**Justificativa:** consultas parametrizadas mantêm o texto digitado pelo usuário separado do código SQL, enquanto a validação bloqueia dados fora do formato esperado.

**Mapeamento para a CIA:** protege confidencialidade e integridade.

### Controle 4: backup 3-2-1

O banco e os arquivos essenciais devem ter três cópias, em pelo menos dois tipos de mídia ou locais, com uma cópia fora do ambiente principal.

**Justificativa:** facilita a recuperação após ransomware, falha humana ou incidente físico.

**Mapeamento para a CIA:** protege principalmente a disponibilidade.

## 7. Política de Segurança Enxuta

1. **Nenhuma chave ou segredo entra no repositório.** Arquivos como `.env`, certificados e credenciais devem estar no `.gitignore` e no gerenciador de segredos.
2. **MFA é obrigatório em todas as contas com acesso ao código, dados ou infraestrutura.**
3. **Toda entrada externa deve ser validada e toda consulta SQL deve ser parametrizada.** Não se deve confiar em dados recebidos pela API.

## 8. Plano básico de resposta a incidentes

### Identificação

- Confirmar os sinais do incidente: segredo publicado, login suspeito, alerta de banco ou atividade anormal.
- Registrar data, hora, sistemas afetados, pessoas envolvidas e evidências.
- Informar o responsável técnico e o encarregado da LGPD.

### Contenção rápida

- Revogar a credencial exposta ou a sessão suspeita.
- Rotacionar todas as chaves relacionadas.
- Bloquear contas e endereços considerados maliciosos.
- Retirar temporariamente a versão insegura da aplicação.
- Preservar logs e impedir exclusão ou alteração das evidências.

### Recuperação

- Corrigir a causa no código e na configuração.
- Restabelecer o serviço com credenciais novas.
- Validar integridade dos dados e revisar alterações não autorizadas.
- Restaurar cópias conhecidas como seguras, quando necessário.
- Aumentar a monitorização e realizar nova revisão de acesso.
- Registrar lições aprendidas e atualizar a política.

## 9. Demonstrações práticas

### Demonstração 1: bloqueio de arquivos de segredo

A configuração `.gitignore` da pasta `demonstracoes` impede o versionamento de arquivos `.env`, chaves privadas e diretórios de credenciais.

Comandos sugeridos para a demonstração:

```powershell
git check-ignore -v demonstracoes/.env
git check-ignore -v demonstracoes/chaves/acesso.pem
```

O resultado esperado mostra que os arquivos são ignorados. Isso demonstra um controle de prevenção contra o versionamento de credenciais.

### Demonstração 2: consultas parametrizadas

O exemplo em `demonstracoes/sanitizacao_sql.py` compara uma construção insegura por concatenação com uma consulta parametrizada segura.

As entradas testadas podem incluir:

```text
alice
' OR 1=1 --
```

Somente o valor `"alice"` deve encontrar o usuário correspondente. O valor malicioso não modifica nem amplia o resultado da consulta. O mesmo princípio deve ser aplicado a qualquer consulta real da aplicação.

## 10. Conclusão

A proteção da Cleithulhu Tech depende de uma combinação de controles técnicos e administrativos. MFA, menor privilégio, gerenciamento seguro de segredos, validação de dados e consultas parametrizadas reduzem os riscos mais importantes. O plano de resposta permite agir rapidamente sem destruir evidências ou ampliar o incidente.

---

## Evidências no projeto

- `.gitignore`
- `demonstracoes/sanitizacao_sql.py`
- `demonstracoes/teste_sanitizacao_sql.py`
- `demonstracoes/checklist_backup_321.md`
- `ROTEIRO_VIDEO.md`
