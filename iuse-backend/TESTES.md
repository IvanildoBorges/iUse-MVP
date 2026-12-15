# Testes da API REST iUse

Este roteiro valida os endpoints Flask documentados pelo Flasgger, as regras do domínio e a persistência SQLite. Execute os exemplos com a API em execução em `http://127.0.0.1:5000` ou use **Try it out** em `/apidocs/`.

## Executar testes automatizados

Na pasta `iuse-backend`, com o ambiente virtual ativado:

```powershell
python -m pytest -v tests
```

Os testes de integração criam um banco SQLite temporário, verificam cadastros, referências, validações, CRUD de item e persistência ao reabrir a aplicação. Eles não alteram o banco local de desenvolvimento.

## Matriz de casos de teste da API REST

| ID | Caso | Método e rota | Entrada/pré-condição | Resultado esperado |
| --- | --- | --- | --- | --- |
| CT-01 | Verificar disponibilidade | `GET /` | Nenhuma | `200`; mensagem `iUse API no ar`. |
| CT-02 | Listar itens sem registros | `GET /itens` | Banco sem itens | `200`; lista `[]`. |
| CT-03 | Criar doador | `POST /doadores` | JSON com nome, e-mail válido e senha com pelo menos seis caracteres | `201`; retorna ID, nome, e-mail e perfil; não retorna senha/hash. |
| CT-04 | Criar beneficiário | `POST /beneficiarios` | JSON válido | `201`; perfil `beneficiario`. |
| CT-05 | E-mail duplicado | `POST /doadores` ou `/beneficiarios` | Repetir e-mail cadastrado | `409`; conflito de integridade. |
| CT-06 | Cadastrar ponto de coleta | `POST /pontos-de-coleta` | Endereço e coordenadas válidos | `201`; retorna `endereco_id`. |
| CT-07 | Validar ponto de coleta | `POST /pontos-de-coleta` | Estado, CEP ou coordenada inválidos | `400`; mensagem de validação. |
| CT-08 | Listar pontos ativos | `GET /pontos-de-coleta` | Um ou mais pontos cadastrados | `200`; array de pontos. |
| CT-09 | Criar item | `POST /itens` | Perfil doador e ponto existentes; campos de item válidos | `201`; item persistido com UUID, status e quantidades. |
| CT-10 | Criar item sem JSON | `POST /itens` | Corpo ausente ou não JSON | `400`; erro informa que é necessário objeto JSON. |
| CT-11 | Criar item sem campo obrigatório | `POST /itens` | Omitir, por exemplo, `tipo` | `400`; identifica o campo obrigatório. |
| CT-12 | Criar item com enum ou UUID inválido | `POST /itens` | Tipo/estado/status fora dos valores aceitos ou UUID inválido | `400`; regra do domínio rejeita os dados. |
| CT-13 | Validar chaves estrangeiras | `POST /itens` | Doador ou ponto inexistente/inativo | `400`; referência inválida, sem item criado. |
| CT-14 | Validar quantidades | `POST /itens` ou `PUT /itens/<id>` | Quantidade negativa, não inteira ou disponível maior que total | `400`; quantidades inconsistentes não são persistidas. |
| CT-15 | Listar e buscar item | `GET /itens`, `GET /itens/<id>` | Item criado no CT-09 | `200`; lista contém o item e busca retorna os mesmos dados. |
| CT-16 | Buscar item inexistente | `GET /itens/<id>` | UUID não cadastrado | `404`; mensagem `Recurso não encontrado.` |
| CT-17 | Atualizar item | `PUT /itens/<id>` | Item existente e todos os campos editáveis | `200`; atualiza os dados sem trocar ID ou doador e preserva quantidades omitidas. |
| CT-18 | Atualizar com dados inválidos | `PUT /itens/<id>` | Omitir campo obrigatório ou enviar valor fora do domínio | `400`; item permanece com dados anteriores. |
| CT-19 | Atualizar item inexistente | `PUT /itens/<id>` | UUID não cadastrado | `404`. |
| CT-20 | Excluir item | `DELETE /itens/<id>` | Item existente | `204`; resposta sem corpo. |
| CT-21 | Confirmar exclusão | `GET /itens/<id>` após CT-20 | Mesmo UUID removido | `404`. |
| CT-22 | Excluir item inexistente | `DELETE /itens/<id>` | UUID não cadastrado | `404`. |
| CT-23 | Confirmar persistência | Reiniciar API e consultar `GET /itens/<id>` | Banco SQLite padrão ou caminho configurado mantido | `200`; registro continua disponível. |

## Roteiro de execução manual — ciclo CRUD de item

1. **Inicie a API** a partir de `iuse-backend`:

   ```powershell
   python main.py
   ```

   Confirme `GET http://127.0.0.1:5000/` ou abra a documentação em `http://127.0.0.1:5000/apidocs/`.

2. **Cadastre um doador** e guarde o `id` da resposta:

   ```powershell
   $doador = Invoke-RestMethod -Method Post `
     -Uri http://127.0.0.1:5000/doadores `
     -ContentType 'application/json' `
     -Body (@{ nome = 'Ana Souza'; email = 'ana@example.com'; senha = 'senha-segura' } | ConvertTo-Json)
   $doador.id
   ```

3. **Cadastre um ponto de coleta** e guarde o `endereco_id`:

   ```powershell
   $ponto = Invoke-RestMethod -Method Post `
     -Uri http://127.0.0.1:5000/pontos-de-coleta `
     -ContentType 'application/json' `
     -Body (@{
       nome_do_local = 'Escola Central'
       endereco = 'Rua das Flores, 10'
       cidade = 'Juazeiro do Norte'
       estado = 'CE'
       cep = '63000-000'
       latitude = -7.2131
       longitude = -39.3153
     } | ConvertTo-Json)
   $ponto.endereco_id
   ```

4. **Confira a listagem inicial**:

   ```powershell
   Invoke-RestMethod -Uri http://127.0.0.1:5000/itens
   ```

5. **Cadastre um item** referenciando os IDs reais recebidos nos passos anteriores. Guarde o UUID do item:

   ```powershell
   $item = Invoke-RestMethod -Method Post `
     -Uri http://127.0.0.1:5000/itens `
     -ContentType 'application/json' `
     -Body (@{
       nome = 'Caderno 10 matérias'
       tipo = 'caderno'
       descricao = 'Caderno em bom estado'
       estado_conservacao = 'bom estado'
       id_ponto_coleta = $ponto.endereco_id
       id_doador = $doador.id
       quantidade_total = 3
       quantidade_disponivel = 3
       limite_por_beneficiario = 1
     } | ConvertTo-Json)
   $item.id
   ```

6. **Consulte a lista e o recurso individual**:

   ```powershell
   Invoke-RestMethod -Uri http://127.0.0.1:5000/itens
   Invoke-RestMethod -Uri "http://127.0.0.1:5000/itens/$($item.id)"
   ```

7. **Atualize o item** com `PUT` (o corpo substitui os campos editáveis):

   ```powershell
   $atualizado = Invoke-RestMethod -Method Put `
     -Uri "http://127.0.0.1:5000/itens/$($item.id)" `
     -ContentType 'application/json' `
     -Body (@{
       nome = 'Caderno 10 matérias revisado'
       tipo = 'caderno'
       descricao = 'Caderno revisado em bom estado'
       estado_conservacao = 'bom estado'
       disponibilidade = 'indisponivel'
       id_ponto_coleta = $ponto.endereco_id
     } | ConvertTo-Json)
   $atualizado.disponibilidade
   ```

8. **Exclua e confirme a ausência**:

   ```powershell
   Invoke-WebRequest -Method Delete -Uri "http://127.0.0.1:5000/itens/$($item.id)"
   try {
     Invoke-RestMethod -Uri "http://127.0.0.1:5000/itens/$($item.id)"
   } catch {
     $_.Exception.Response.StatusCode
   }
   ```

   A exclusão deve responder `204`; a consulta seguinte deve responder `404`.

9. **Verifique a persistência**: antes de excluir o item, reinicie o servidor e repita o passo 6. Como o SQLite é gravado em `instance/iuse.sqlite3`, o registro permanece entre inicializações. Se `IUSE_DATABASE_PATH` estiver configurada, mantenha esse arquivo entre reinicializações.

> O CRUD de item é o ciclo coberto por esta entrega. O esquema também possui as entidades de reserva, entrega, retirada, avaliação e impacto do DER; suas rotas de negócio serão incrementadas em etapas futuras.
