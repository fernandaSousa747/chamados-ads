# Testes Manuais do CRUD de Chamados

Testes executados pela Swagger UI (`/apidocs/`) com o servidor recém-iniciado.

## Teste 1: Listar sem registros

- **Operação:** GET /chamados
- **Resultado esperado:** 200 e array vazio
- **Observado:** 200 e `[]`
- **Resultado:** Sucesso

## Teste 2: Cadastrar dois chamados diferentes

### 2.1 Primeiro chamado

- **Operação:** POST /chamados
- **JSON enviado:**

```json
{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media"
}
```

- **Resultado esperado:** 201, id gerado e status inicial "aberto"
- **Observado:** 201, `id: 1`, `status: aberto`
- **Resultado:** Sucesso

### 2.2 Segundo chamado

- **Operação:** POST /chamados
- **JSON enviado:**

```json
{
  "titulo": "Computador não liga",
  "descricao": "O computador da sala 2 não dá sinal de vídeo.",
  "solicitante": "Carlos",
  "prioridade": "alta"
}
```

- **Resultado esperado:** 201, id diferente do primeiro e status inicial "aberto"
- **Observado:** 201, `id: 2`, `status: aberto`
- **Resultado:** Sucesso

## Teste 3: Listar os chamados

- **Operação:** GET /chamados
- **Resultado esperado:** os dois registros cadastrados
- **Observado:** 200 e array com 2 chamados: id 1 ("Impressora sem conexão", Ana) e id 2 ("Computador não liga", Carlos), ambos com status "aberto"
- **Resultado:** Sucesso

## Teste 4: Consultar cada chamado pelo ID

### 4.1 Chamado 1

- **Operação:** GET /chamados/1
- **Resultado esperado:** 200 e os dados do chamado 1
- **Observado:** 200, `id: 1`, título "Impressora sem conexão", solicitante "Ana", prioridade "media", status "aberto"
- **Resultado:** Sucesso

### 4.2 Chamado 2

- **Operação:** GET /chamados/2
- **Resultado esperado:** 200 e os dados do chamado 2
- **Observado:** 200, `id: 2`, título "Computador não liga", solicitante "Carlos", prioridade "alta", status "aberto"
- **Resultado:** Sucesso

## Teste 5: Atualizar o primeiro chamado

- **Operação:** PUT /chamados/1
- **JSON enviado:**

```json
{
  "titulo": "Impressora sem conexão",
  "descricao": "Problema resolvido após trocar o cabo de rede.",
  "solicitante": "Ana",
  "status": "em andamento",
  "prioridade": "alta"
}
```

- **Resultado esperado:** 200, mesmo ID e campos atualizados
- **Observado:** 200, `id: 1` preservado, `descricao` atualizada, `status: em andamento`, `prioridade: alta`
- **Resultado:** Sucesso

## Teste 6: Consultar os dois chamados novamente

### 6.1 Chamado 1

- **Operação:** GET /chamados/1
- **Resultado esperado:** 200 e dados atualizados
- **Observado:** 200, `id: 1`, `descricao: "Problema resolvido após trocar o cabo de rede."`, `status: em andamento`, `prioridade: alta`
- **Resultado:** Sucesso

### 6.2 Chamado 2

- **Operação:** GET /chamados/2
- **Resultado esperado:** 200 e dados preservados, sem alteração
- **Observado:** 200, `id: 2`, título "Computador não liga", solicitante "Carlos", prioridade "alta", status "aberto", descrição original
- **Resultado:** Sucesso

## Teste 7: Excluir o primeiro chamado

- **Operação:** DELETE /chamados/1
- **Resultado esperado:** 204, sem corpo
- **Observado:** 204, sem corpo na resposta
- **Resultado:** Sucesso

## Teste 8: Consultar o chamado excluído

- **Operação:** GET /chamados/1
- **Resultado esperado:** 404 e mensagem JSON informando que não foi encontrado
- **Observado:** 404 e corpo `{"mensagem": "Chamado não encontrado"}`
- **Resultado:** Sucesso

## Teste 9: Listar novamente

- **Operação:** GET /chamados
- **Resultado esperado:** apenas o segundo chamado
- **Observado:** 200 e array com 1 chamado: id 2 ("Computador não liga", Carlos, prioridade "alta", status "aberto")
- **Resultado:** Sucesso

## Teste 10: Atualizar e excluir um ID inexistente

### 10.1 PUT com ID inexistente

- **Operação:** PUT /chamados/999
- **JSON enviado:**

```json
{
  "titulo": "Teste",
  "descricao": "Teste com id inexistente",
  "solicitante": "Teste",
  "status": "aberto",
  "prioridade": "baixa"
}
```

- **Resultado esperado:** 404, sem alterar os registros existentes
- **Observado:** 404 e corpo `{"mensagem": "Chamado não encontrado"}`
- **Resultado:** Sucesso

### 10.2 DELETE com ID inexistente

- **Operação:** DELETE /chamados/999
- **Resultado esperado:** 404, sem alterar os registros existentes
- **Observado:** 404 e corpo `{"mensagem": "Chamado não encontrado"}`
- **Resultado:** Sucesso

### 10.3 Conferência dos registros após os testes com ID inexistente

- **Operação:** GET /chamados
- **Resultado esperado:** lista inalterada, apenas o chamado 2
- **Observado:** 200 e array com 1 chamado: id 2 ("Computador não liga", Carlos, prioridade "alta", status "aberto")
- **Resultado:** Sucesso

## Conclusão

Os 10 cenários do roteiro foram executados pela Swagger UI e todos apresentaram o resultado esperado. Nenhuma falha foi encontrada, portanto não foram necessárias correções no código.

