# Sistema iUse

*A educação que circula entre todos.*

<img src="docs/imagens/capa.png" width="600" alt="Capa do projeto iUse"/>

## Time do projeto

- **Cicero Ivanildo Borges Alves** — Facilitador, Scrum Master, Product Owner, UX/UI Designer, redator geral e desenvolvedor.
- **Maria Fernanda Sousa Silva** — Redatora, UI Designer e desenvolvedora.
- **Yan Brasil Angelim de Brito** — Redator, UI Designer e desenvolvedor.

## Descrição do projeto

O iUse é uma plataforma que conecta doadores e beneficiários para a doação e distribuição de materiais escolares em bom estado, com foco em pessoas em situação de vulnerabilidade social. A solução promove o reaproveitamento de recursos educacionais e pode ser utilizada por escolas, ONGs e projetos sociais para organizar campanhas de arrecadação e apoiar uma distribuição mais justa e transparente.

O projeto é inspirado na Clean Architecture: organiza as entidades e regras de negócio separadamente dos serviços e interfaces, favorecendo legibilidade, manutenção e testabilidade. O repositório contém o MVP frontend em HTML, CSS e JavaScript e a API REST em Flask desenvolvida para o EP2.

## Seção extensionista

### 1. Resumo e possíveis usos da solução

Além de facilitar doações individuais, o iUse amplia o acesso a materiais escolares essenciais, contribuindo para a permanência e o desempenho educacional. Escolas, ONGs e projetos sociais podem utilizar a plataforma para organizar campanhas de arrecadação e conectar os recursos disponíveis às pessoas que precisam deles.

### 2. O que é modelagem física de dados e por que ela importa?

O projeto físico de banco de dados transforma o modelo conceitual — normalmente representado por diagramas, como o DER — em tabelas que podem ser criadas e utilizadas por um Sistema de Gerenciamento de Banco de Dados (SGBD). Nessa fase são definidos tipos de dados, chaves primárias e estrangeiras, índices e regras de integridade.

Essa etapa conecta a teoria à prática: o que antes era um desenho passa a ser código SQL que pode ser executado e validado. Isso ajuda a compreender como os dados são organizados, protegidos contra inconsistências e acessados. Nesta entrega, o esquema SQLite implementa o modelo conceitual; a separação da infraestrutura permite considerar uma migração futura para PostgreSQL.

### 3. Como o design focado no usuário melhora os sistemas?

O *wireframe* atua como o esqueleto da interface: define a hierarquia de informações e o fluxo de ações antes da aplicação visual. Seu processo inclui o mapeamento das telas do MVP, seleção da ferramenta (Figma), organização da hierarquia, padronização de componentes e estabelecimento da navegação. Essa etapa ajuda a validar a qualidade da interface com usuários não familiarizados, reduzindo a carga cognitiva e o tempo de aprendizado.

O design centrado no usuário (DCU) coloca a empatia como um de seus pilares. Ao se colocar no lugar do usuário, o desenvolvimento pode promover inclusão digital, acessibilidade e responsabilidade ética, reduzindo barreiras para usuários iniciantes ou experientes.

### 4. Como o iUse funciona?

O doador cadastra um item informando categoria, estado de conservação e ponto de coleta. O beneficiário pode pesquisar materiais disponíveis, realizar uma reserva e receber orientações para retirada. Após a entrega, o sistema pode atualizar o status do item e registrar dados de impacto social e ecológico. A API desta entrega implementa cadastros de perfil e ponto de coleta e o ciclo CRUD de itens; reserva, entrega, retirada, avaliação e impacto estão previstos no esquema do banco para etapas futuras.

### 5. O que é Arquitetura de Software?

A arquitetura de software define como um sistema é organizado, seus componentes, responsabilidades e comunicação. No iUse, as preocupações com manutenção e evolução orientaram a separação entre domínio, serviços, infraestrutura e interfaces. O projeto busca aplicar o Princípio da Responsabilidade Única (SRP) e o encapsulamento, promovendo baixo acoplamento e proteção das informações. O modelo relacional e os testes automatizados contribuem para a consistência e confiabilidade do sistema.

### 6. Como utilizar a aplicação frontend

O MVP frontend pode ser aberto em qualquer navegador moderno. Como foi desenvolvido com HTML, CSS e JavaScript sem framework, recomendamos usar o Visual Studio Code com a extensão Live Server: abra `iuse-frontend/index.html` e selecione **Open with Live Server**.

O sistema busca aproximar doações de quem precisa e incentivar a economia circular por meio do reaproveitamento de materiais escolares. Jovens, escolas e comunidades em situação de vulnerabilidade socioeconômica podem utilizar a solução para encontrar itens em bom estado.

## Protótipos

Protótipos navegáveis Figma do MVP:

- [Mobile](https://www.figma.com/proto/9jqNWlc8OfKkiuAOGsiUQE/iUse?node-id=92-569&p=f&t=m6rzASS8Kh4UNTcv-1&scaling=scale-down&content-scaling=fixed&page-id=82%3A2&starting-point-node-id=92%3A569)
- [Desktop](https://www.figma.com/proto/9jqNWlc8OfKkiuAOGsiUQE/iUse?node-id=300-1240&p=f&t=fZ0MNb7164nYwL2X-1&scaling=scale-down&content-scaling=fixed&page-id=300%3A1239&starting-point-node-id=300%3A1240)

## API REST

A API usa Flask para expor recursos HTTP, Flasgger para documentar as operações e SQLite para persistência local. A interface HTTP valida e traduz as requisições; as regras de negócio permanecem no domínio. O acesso SQL está isolado na infraestrutura e nos repositórios.

### Modelo ER

![Modelo ER conceitual do iUse](docs/imagens/modelo-er.png)

O esquema SQLite contempla as entidades `Usuario`, `Doador`, `Beneficiario`, `Item`, `Imagem`, `Ponto_de_Coleta`, `Reserva`, `Entrega`, `Retirada`, `Avaliacao` e `Impacto`, com chaves estrangeiras, restrições e índices. As operações REST desta entrega incluem cadastro de perfis e pontos de coleta e o ciclo CRUD de itens. Os recursos ainda sem rotas próprias estão mapeados no banco para apoiar a evolução futura.

### Estrutura do backend

```text
iuse-backend/
├── app/
│   ├── domain/                 # Entidades, enums e regras de negócio
│   ├── infrastructure/         # SQLite, schema.sql e repositórios
│   ├── interfaces/
│   │   └── api/                # Rotas Flask e configuração Flasgger
│   ├── services/               # Casos de uso e orquestração da API
│   └── utils/
├── tests/                      # Testes unitários e de integração
├── main.py                     # Inicialização da API
├── requirements.txt
└── Dockerfile
```

### Rotas disponíveis

| Método | Rota | O que faz | Respostas principais |
| --- | --- | --- | --- |
| `GET` | `/` | Verifica se a API está no ar | `200` |
| `POST` | `/doadores` | Cria usuário e especialização de doador | `201`, `400`, `409` |
| `POST` | `/beneficiarios` | Cria usuário e especialização de beneficiário | `201`, `400`, `409` |
| `GET` | `/pontos-de-coleta` | Lista pontos ativos | `200` |
| `POST` | `/pontos-de-coleta` | Cadastra um ponto de coleta | `201`, `400` |
| `GET` | `/itens` | Lista os itens cadastrados | `200` |
| `POST` | `/itens` | Cadastra item relacionado a doador e ponto existentes | `201`, `400` |
| `GET` | `/itens/<item_id>` | Busca um item pelo identificador | `200`, `404` |
| `PUT` | `/itens/<item_id>` | Atualiza os campos editáveis do item | `200`, `400`, `404` |
| `DELETE` | `/itens/<item_id>` | Remove um item | `204`, `404` |

`POST /itens` exige um doador já cadastrado em `/doadores` e um ponto ativo obtido em `/pontos-de-coleta`. O banco também aplica essas referências com chaves estrangeiras. O cadastro de perfil recebe `nome`, `email` e `senha`; a senha é persistida como hash e nunca é devolvida pela API.

Valores aceitos para os enums do domínio:

| Campo | Valores |
| --- | --- |
| `tipo` | `caderno`, `estojo`, `livro`, `mochila`, `lápis`, `caneta`, `outro` |
| `estado_conservacao` | `perfeito estado`, `bom estado`, `estado regular` |
| `disponibilidade` | `disponivel`, `indisponivel` |

Os campos de quantidade do item são opcionais ao criar: `quantidade_total` e `quantidade_disponivel` iniciam em `1`, e `limite_por_beneficiario` inicia em `1`. A quantidade disponível não pode exceder a total. Em `PUT`, os campos editáveis são obrigatórios; o ID, o doador e a data de criação são preservados.

### Documentação, exemplos de requisição e resposta

Com a API em execução, acesse a documentação interativa do Swagger em **[http://127.0.0.1:5000/apidocs/](http://127.0.0.1:5000/apidocs/)**. A especificação em JSON fica em `http://127.0.0.1:5000/apispec_1.json`.

O exemplo PowerShell a seguir cadastra doador, ponto de coleta e item usando os identificadores retornados em cada etapa:

```powershell
$doador = Invoke-RestMethod -Method Post `
  -Uri http://127.0.0.1:5000/doadores `
  -ContentType 'application/json' `
  -Body (@{ nome = 'Ana Souza'; email = 'ana@example.com'; senha = 'senha-segura' } | ConvertTo-Json)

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

$item | ConvertTo-Json
```

Exemplo de resposta `201 Created` (IDs e data são gerados no momento da requisição):

```json
{
  "id": "d3e312af-ac1c-4ab9-a5a3-e4986bd4eb21",
  "nome": "Caderno 10 matérias",
  "tipo": "caderno",
  "descricao": "Caderno em bom estado",
  "estado_conservacao": "bom estado",
  "disponibilidade": "disponivel",
  "quantidade_total": 3,
  "quantidade_disponivel": 3,
  "limite_por_beneficiario": 1,
  "id_ponto_coleta": 1,
  "id_doador": "550e8400-e29b-41d4-a716-446655440000",
  "criado_em": "2026-12-14T20:00:00+00:00"
}
```

O `item_id` usado nas rotas individuais é o campo `id` do item, gerado pela API — não o `id_doador`.

### Possíveis usos da API

Uma escola pública, ONG ou projeto social que organiza uma campanha de arrecadação pode consultar `GET /itens` e exibir em um site ou painel os materiais cadastrados, seu estado de conservação e ponto de coleta. Um aplicativo ou formulário parceiro pode cadastrar doações por `POST /itens` e marcar um item como indisponível por `PUT /itens/<item_id>` quando for retirado. Dessa forma, doadores, organizadores e beneficiários trabalham com informações compartilhadas e atualizadas.

### Executar localmente

Requisitos: Python 3.11 ou superior e `pip`.

No PowerShell, a partir da raiz do repositório:

```powershell
cd iuse-backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python main.py
```

No Linux ou macOS:

```bash
cd iuse-backend
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
```

O servidor fica disponível em `http://127.0.0.1:5000`. Para desenvolvimento com o recarregamento automático, a partir de `iuse-backend`, também é possível executar:

```bash
flask --app app.interfaces.api.main run --debug
```

Por padrão, o SQLite é criado em `iuse-backend/instance/iuse.sqlite3`.

Para encerrar o servidor, pressione `Ctrl+C`. Para desativar o ambiente virtual, execute `deactivate`.

### Docker

O Docker Desktop deve estar instalado e em execução. A partir da raiz do repositório:

```powershell
docker build -t iuse-api ./iuse-backend
docker run --rm -p 5000:5000 -v iuse-data:/app/instance iuse-api
```

O volume `iuse-data` mantém o arquivo SQLite fora do ciclo de vida do contêiner. Acesse `http://127.0.0.1:5000/apidocs/` para abrir a documentação da API.

## Testes automatizados e roteiro manual

Os testes automatizados estão em `iuse-backend/tests/`. Com o ambiente virtual ativo e o terminal dentro de `iuse-backend`, execute:

```bash
python -m pytest -v tests
```

A matriz dos casos de teste da API REST e o roteiro manual de execução do ciclo CRUD completo estão em [`iuse-backend/TESTES.md`](iuse-backend/TESTES.md). Os testes de integração usam um banco SQLite temporário, sem alterar a base local.

## Integração Contínua (CI)

Integração Contínua verifica automaticamente se as alterações funcionam, se os testes passam e se o projeto pode ser empacotado. Isso ajuda a encontrar problemas cedo, em um ambiente padronizado, reduzindo o risco de incompatibilidades entre máquinas. A CI também incentiva testes automatizados que ajudam a evitar regressões.

A esteira usa **GitHub Actions** e está configurada em [`.github/workflows/ci-pipeline.yml`](.github/workflows/ci-pipeline.yml). Ela é acionada em cada **push** ou **pull request** para a branch `main`. O pipeline roda no Ubuntu, trabalha na pasta `iuse-backend` e executa as seguintes etapas, em ordem:

| # | Etapa | O que faz |
| --- | --- | --- |
| 1 | Checkout | Baixa o código fonte para a máquina virtual |
| 2 | Configurar Python | Instala a versão Python definida no workflow |
| 3 | Instalar dependências | Atualiza `pip` e instala `requirements.txt` |
| 4 | Lint (Flake8) | Procura erros graves, como sintaxe inválida e nomes não definidos |
| 5 | Testes (Pytest) | Executa os testes da pasta `tests/` |
| 6 | Build do Docker | Confirma que a imagem da API é construída |

Se uma etapa falhar, as seguintes não são executadas e o workflow é marcado como reprovado. Para consultar os resultados, abra a aba **Actions** do repositório. Um ✅ verde indica sucesso; um ❌ vermelho indica que é necessário consultar os logs daquela execução.

## Estrutura do projeto e responsabilidades

```text
iUse-MVP/
├── .github/workflows/ci-pipeline.yml
├── docs/imagens/             # Capa, imagens de execução e modelo ER
├── iuse-backend/
│   ├── app/
│   │   ├── domain/           # Entidades, enums, mixins e regras de negócio
│   │   ├── infrastructure/   # SQLite, schema.sql e repositórios
│   │   ├── interfaces/       # API Flask e interface CLI existente
│   │   ├── services/         # Serviços e casos de uso
│   │   └── utils/
│   ├── tests/                # Testes unitários e de integração
│   ├── main.py
│   ├── requirements.txt
│   └── Dockerfile
└── iuse-frontend/            # MVP HTML, CSS e JavaScript
```

- **`app/domain/models`**: entidades do negócio, como `Usuario`, `Doador`, `Beneficiario`, `Item`, `Reserva`, `Ponto_de_Coleta` e `Entrega`.
- **`app/domain/enums`**: valores permitidos para categorias, conservação e disponibilidade.
- **`app/domain/mixins`**: comportamentos reutilizáveis, como `AutenticavelMixin`.
- **`app/services`**: serviços de aplicação e orquestração de regras entre entidades.
- **`app/infrastructure`**: conexão SQLite, esquema relacional e repositórios de persistência.
- **`app/interfaces`**: interação com consumidores da aplicação, incluindo a API REST Flask e a CLI existente.
- **`tests`**: testes automatizados das regras de domínio e das rotas da API.

O `main.py` atua como ponto de entrada e inicia a API; a camada de interface HTTP delega validações de domínio e persistência aos serviços e repositórios. Os testes ficam isolados em `tests/`.

## Imagens da execução

Imagens que ilustram partes do desenvolvimento e da execução do projeto:

**Seleção do tipo de usuário (doador/beneficiário)**

<img src="docs/imagens/tipo_De_usuarios.jpg" width="300" alt="Seleção do tipo de usuário"/>

**Usuário preenchido**

<img src="docs/imagens/usuario_preenchido.jpg" width="300" alt="Formulário de usuário preenchido"/>

**Fim da execução**

<img src="docs/imagens/fim_da_execucao.jpg" width="300" alt="Finalização da execução"/>

**Testes automatizados**

<img src="docs/imagens/testes_da_parte_de_ivanildo.png" width="300" alt="Testes automatizados do projeto"/>
<img src="docs/imagens/testes.jpg" width="300" alt="Resultado dos testes"/>
