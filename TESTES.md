# Relatório e Guia de Testes — Sistema iUse (EP2)

Este documento complementa o README.md (localizado na raiz do repositório) e apresenta o plano, os casos de teste, as justificativas técnicas e as instruções de execução para validar a API RESTful do Sistema iUse.

## 1. Escopo e Estratégia de Validação

O objetivo desta validação é assegurar que a camada de interface HTTP (iuse-backend/app/interfaces/api) respeite corretamente os verbos e status do protocolo HTTP, integre-se sem falhas às regras de negócio da camada de domínio (app/domain) e trate adequadamente entradas válidas e inválidas.

A estratégia foca em Testes Funcionais de Caixa-Preta da API REST, verificando cada endpoint (GET, POST, PUT, DELETE), payloads JSON, códigos de retorno e tratamento de exceções (400 Bad Request e 404 Not Found).

## 2. Ambiente e Preparação

A partir da raiz do repositório (onde se encontram o README.md e este TESTES.md), acesse a pasta do backend, ative o ambiente virtual e certifique-se de que as dependências estão instaladas (Python 3.11+ recomendado):

cd iuse-backend
source venv/bin/activate   # No Windows: venv\Scripts\activate
pip install -r requirements.txt


Para iniciar o servidor da API localmente:

flask --app app.interfaces.api.main run --debug


URL Base: http://127.0.0.1:5000

Documentação Interativa (Swagger UI): http://127.0.0.1:5000/apidocs/

> Nota sobre o armazenamento em memória: Nesta etapa, a API persiste os dados no dicionário itens em memória RAM. Ao reiniciar o servidor Flask, todos os registros são limpos.

3. Matriz de Casos de Teste da API REST

A tabela abaixo cobre todas as rotas implementadas, contemplando tanto os fluxos de sucesso ("caminho feliz") quanto os cenários de erro e validação de borda, justificando o uso adequado dos métodos e status HTTP.


| ID | Caso de Teste | Método e Rota | Entrada / Pré-condição | Status Esperado | Resultado Esperado e Justificativa |
| :--- | :--- | :--- | :--- | :---: | :--- |
| **CT-01** | Verificar saúde da API | `GET /` | Nenhuma | `200 OK` | Retorna `{"mensagem": "iUse API no ar"}`. Confirma que o servidor Flask está ativo e respondendo. |
| **CT-02** | Listar itens (base vazia) | `GET /itens` | Nenhuma (servidor recém-iniciado) | `200 OK` | Retorna uma lista JSON vazia `[]`. O método GET é idempotente e não altera o estado. |
| **CT-03** | Cadastrar item válido | `POST /itens` | JSON completo com `nome`, `tipo`, `descricao`, `estado_conservacao`, `id_ponto_coleta` e `id_doador` (UUID válido) | `201 Created` | Retorna o objeto criado com `id` (UUID), `disponibilidade` (`"disponivel"`) e `criado_em` (ISO 8601) gerados pela API. Status 201 indica criação de recurso. |
| **CT-04** | Listar itens (com registros) | `GET /itens` | Executar após o CT-03 | `200 OK` | Retorna um array contendo o item cadastrado no CT-03 com todos os seus atributos serializados. |
| **CT-05** | Cadastrar sem corpo JSON | `POST /itens` | Requisição sem body ou `Content-Type` inválido | `400 Bad Request` | Retorna `{"mensagem": "Envie os dados do item em formato JSON"}`. Bloqueia requisições malformadas antes de acessar o domínio. |
| **CT-06** | Cadastrar sem campo obrigatório | `POST /itens` | JSON válido omitindo um campo obrigatório (ex.: `id_doador` ou `nome`) | `400 Bad Request` | Retorna `{"mensagem": "Campo obrigatório: <campo>"}`. Garante a integridade mínima exigida pela rota. |
| **CT-07** | Cadastrar com Enum inválido | `POST /itens` | JSON com `tipo: "xyz"` ou `estado_conservacao: "quebrado"` | `400 Bad Request` | Retorna mensagem de `ValueError` do domínio (ex.: `"'xyz' is not a valid TipoItem"`). Garante que apenas valores permitidos entrem no sistema. |
| **CT-08** | Cadastrar com UUID inválido | `POST /itens` | JSON com `id_doador: "12345"` | `400 Bad Request` | Retorna mensagem de erro de validação de UUID da entidade Item, protegendo a integridade referencial do doador. |
| **CT-09** | Buscar item por ID existente | `GET /itens/<item_id>` | `<item_id>` obtido no CT-03 | `200 OK` | Retorna o objeto JSON exato correspondente ao item solicitado. |
| **CT-10** | Buscar item por ID inexistente | `GET /itens/<item_id>` | `<item_id>` aleatório não cadastrado | `404 Not Found` | Retorna `{"mensagem": "Recurso não encontrado"}`. Uso semântico correto de 404 para recurso ausente. |
| **CT-11** | Atualizar item válido | `PUT /itens/<item_id>` | `<item_id>` existente + JSON completo (`nome`, `tipo`, `descricao`, `estado_conservacao`, `disponibilidade`, `id_ponto_coleta`) | `200 OK` | Atualiza os campos editáveis (ex.: muda `disponibilidade` para `"indisponivel"`) e preserva imutáveis os campos `id`, `id_doador` e `criado_em`. |
| **CT-12** | Atualizar sem campo obrigatório | `PUT /itens/<item_id>` | `<item_id>` existente + JSON omitindo `disponibilidade` | `400 Bad Request` | Retorna `{"mensagem": "Campo obrigatório: disponibilidade"}`, pois o verbo PUT exige a representação completa do recurso atualizável. |
| **CT-13** | Atualizar item inexistente | `PUT /itens/<item_id>` | `<item_id>` inexistente + JSON válido | `404 Not Found` | Retorna `{"mensagem": "Recurso não encontrado"}` antes de processar o payload. |
| **CT-14** | Remover item existente | `DELETE /itens/<item_id>` | `<item_id>` existente | `204 No Content` | Remove o item da memória e retorna corpo vazio (`""`). Status 204 confirma sucesso sem necessidade de payload de retorno. |
| **CT-15** | Confirmar remoção do item | `GET /itens/<item_id>` | Mesmo `<item_id>` removido no CT-14 | `404 Not Found` | Retorna `{"mensagem": "Recurso não encontrado"}`, comprovando que a exclusão foi efetivada. |
| **CT-16** | Remover item inexistente | `DELETE /itens/<item_id>` | `<item_id>` já removido ou inválido | `404 Not Found` | Retorna `{"mensagem": "Recurso não encontrado"}`. |


4. Roteiro de Execução Manual (Ciclo de Vida Completo)

Com o servidor rodando (flask --app app.interfaces.api.main run --debug), os testes podem ser executados visualmente pelo Swagger UI (http://127.0.0.1:5000/apidocs/, clicando em Try it out e Execute) ou via terminal utilizando curl na sequência abaixo:

- Passo 1: Verificar disponibilidade e listagem inicial (CT-01 e CT-02)

curl -i http://127.0.0.1:5000/
curl -i http://127.0.0.1:5000/itens


- Passo 2: Criar um novo item (CT-03)

curl -i -X POST http://127.0.0.1:5000/itens \
  -H "Content-Type: application/json" \
  -d '{
    "nome": "Caderno 10 matérias",
    "tipo": "caderno",
    "descricao": "Caderno espiral, poucas folhas usadas",
    "estado_conservacao": "bom estado",
    "id_ponto_coleta": 1,
    "id_doador": "550e8400-e29b-41d4-a716-446655440000"
  }'


> Copie o valor do campo "id" retornado na resposta 201 Created para usar nos passos seguintes.

- Passo 3: Testar validação de erro (CT-06 e CT-07)

# Tentativa sem o campo obrigatório id_doador (esperado: 400 Bad Request)
curl -i -X POST http://127.0.0.1:5000/itens \
  -H "Content-Type: application/json" \
  -d '{
    "nome": "Mochila Escolar",
    "tipo": "mochila",
    "descricao": "Mochila azul",
    "estado_conservacao": "bom estado",
    "id_ponto_coleta": 1
  }'


- Passo 4: Consultar e atualizar o item (CT-09 e CT-11)

Substitua <ID> pelo identificador gerado no Passo 2:

# Consulta individual (esperado: 200 OK)
curl -i http://127.0.0.1:5000/itens/<ID>

# Atualização de status para indisponível (esperado: 200 OK)
curl -i -X PUT http://127.0.0.1:5000/itens/<ID> \
  -H "Content-Type: application/json" \
  -d '{
    "nome": "Caderno 10 matérias",
    "tipo": "caderno",
    "descricao": "Caderno espiral, sem folhas usadas",
    "estado_conservacao": "bom estado",
    "disponibilidade": "indisponivel",
    "id_ponto_coleta": 1
  }'


- Passo 5: Excluir e confirmar remoção (CT-14 e CT-15)

# Remoção (esperado: 204 No Content)
curl -i -X DELETE http://127.0.0.1:5000/itens/<ID>

# Nova consulta para confirmar ausência (esperado: 404 Not Found)
curl -i http://127.0.0.1:5000/itens/<ID>