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


# Testes Manuais da API de Chamados com SQLite

Testes executados pela Swagger UI (`/apidocs/`). O banco é o arquivo `instance/chamados.sqlite`. Os IDs usados são os retornados pela API.

## Teste 1: Cadastrar o chamado A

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

- **Resultado esperado:** 201, id gerado pelo banco e status "aberto"
- **Observado:** chamado criado com `id: 2` e `status: aberto` (o id foi confirmado na listagem do Teste 4)
- **Resultado:** Sucesso

## Teste 2: Consultar o chamado A depois de reiniciar a API

- **Operação:** servidor parado e iniciado de novo; depois GET /chamados/2
- **Resultado esperado:** 200 e os dados do chamado A, provando a persistência
- **Observado:** 200 com `id: 2`, título "Impressora sem conexão", solicitante "Ana", prioridade "media", status "aberto"
- **Resultado:** Sucesso

## Teste 3: Cadastrar o chamado B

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

- **Resultado esperado:** 201, id diferente do chamado A e status "aberto"
- **Observado:** 201, `id: 3`, `status: aberto`
- **Resultado:** Sucesso

## Teste 4: Listar os chamados

- **Operação:** GET /chamados
- **Resultado esperado:** 200 e array com todos os chamados, em ordem de id
- **Observado:** 200 e 3 chamados: id 1 e id 2 (ambos "Impressora sem conexão", Ana, "aberto") e id 3 ("Computador não liga", Carlos, "aberto")
- **Resultado:** Sucesso

## Teste 5: Atualizar o chamado A

- **Operação:** PUT /chamados/2
- **JSON enviado:**

```json
{
  "titulo": "Impressora sem conexão",
  "descricao": "Problema resolvido após trocar o cabo de rede.",
  "solicitante": "Ana",
  "prioridade": "alta",
  "status": "em andamento"
}
```

- **Resultado esperado:** 200, mesmo ID e campos atualizados
- **Observado:** 200, `id: 2` preservado, descrição atualizada, prioridade "alta", status "em andamento"
- **Resultado:** Sucesso


## Teste 6: Consultar o chamado A atualizado depois de reiniciar a API

- **Operação:** servidor parado e iniciado de novo; depois GET /chamados/2
- **Resultado esperado:** 200 e os dados atualizados do chamado A, provando que a atualização foi persistida
- **Observado:** 200, `id: 2`, descrição "Problema resolvido após trocar o cabo de rede.", prioridade "alta", status "em andamento"
- **Resultado:** Sucesso

## Teste 7: Conferir que os demais chamados não foram alterados

### 7.1 Chamado B

- **Operação:** GET /chamados/3 (depois de atualizar o chamado A e reiniciar a API)
- **Resultado esperado:** 200 e dados iguais aos do cadastro
- **Observado:** 200, `id: 3`, título "Computador não liga", solicitante "Carlos", prioridade "alta", status "aberto"
- **Resultado:** Sucesso

### 7.2 Chamado de id 1

- **Operação:** GET /chamados/1 (depois de atualizar o chamado A e reiniciar a API)
- **Resultado esperado:** 200 e dados sem alteração
- **Observado:** 200, `id: 1`, título "Impressora sem conexão", solicitante "Ana", prioridade "media", status "aberto"
- **Resultado:** Sucesso


## Teste 8: Excluir o chamado A

- **Operação:** DELETE /chamados/2
- **Resultado esperado:** 204, sem corpo
- **Observado:** 204, sem corpo na resposta
- **Resultado:** Sucesso


## Teste 9: Consultar o chamado A excluído depois de reiniciar a API

- **Operação:** servidor parado e iniciado de novo; depois GET /chamados/2
- **Resultado esperado:** 404 e mensagem JSON informando que não foi encontrado
- **Observado:** 404 e corpo `{"mensagem": "Chamado não encontrado"}`
- **Resultado:** Sucesso

## Teste 10: Listar os chamados depois da exclusão

- **Operação:** GET /chamados
- **Resultado esperado:** 200 e apenas os chamados que não foram excluídos
- **Observado:** 200 e array com 2 chamados: id 1 ("Impressora sem conexão", Ana, prioridade "media", status "aberto") e id 3 ("Computador não liga", Carlos, prioridade "alta", status "aberto"); o id 2 não aparece
- **Resultado:** Sucesso

## Teste 11: Consultar, atualizar e excluir um ID inexistente

### 11.1 Consulta de ID inexistente

- **Operação:** GET /chamados/999
- **Resultado esperado:** 404 e mensagem JSON informando que não foi encontrado
- **Observado:** 404 e corpo `{"mensagem": "Chamado não encontrado"}`
- **Resultado:** Sucesso

### 11.2 Atualização de ID inexistente

- **Operação:** PUT /chamados/999
- **JSON enviado:**

```json
{
  "titulo": "Teste",
  "descricao": "Teste com id inexistente",
  "solicitante": "Teste",
  "prioridade": "baixa",
  "status": "aberto"
}
```

- **Resultado esperado:** 404, sem alterar os registros existentes
- **Observado:** 404 e corpo `{"mensagem": "Chamado não encontrado"}`
- **Resultado:** Sucesso

### 11.3 Exclusão de ID inexistente

- **Operação:** DELETE /chamados/999
- **Resultado esperado:** 404, sem alterar os registros existentes
- **Observado:** 404 e corpo `{"mensagem": "Chamado não encontrado"}`
- **Resultado:** Sucesso

## Teste 12: Cadastrar sem um campo obrigatório (validação)

- **Operação:** POST /chamados
- **JSON enviado (sem o campo `solicitante`):**

```json
{
  "titulo": "Chamado sem solicitante",
  "descricao": "Teste de validação",
  "prioridade": "baixa"
}
```

- **Resultado esperado:** 400 e mensagem informando o campo obrigatório, sem gravar nada no banco
- **Observado:** 400 e corpo `{"mensagem": "O campo 'solicitante' é obrigatório e deve ser um texto não vazio"}`
- **Resultado:** Sucesso

## Teste 13: Conferência final dos registros

- **Operação:** GET /chamados (depois dos testes com ID inexistente e do cadastro recusado)
- **Resultado esperado:** 200 e apenas os chamados 1 e 3, sem alterações
- **Observado:** 200 e array com 2 chamados: id 1 ("Impressora sem conexão", Ana, prioridade "media", status "aberto") e id 3 ("Computador não liga", Carlos, prioridade "alta", status "aberto")
- **Resultado:** Sucesso

## Conclusão

Os cenários foram executados pela Swagger UI com os IDs retornados pela API. O cadastro, a atualização e a exclusão foram conferidos depois de reiniciar a API, e todos apresentaram o resultado esperado, o que comprova a persistência no SQLite. Nenhuma falha foi encontrada.