# Sistema iUse
*A educação que circula entre todos*

<img src="docs/imagens/capa.png"/>

## Time do Projeto
- **Cicero Ivanildo Borges Alves** – Facilitador, Scrum Master, Product Owner, UX/UI Designer, Redator Geral e Desenvolvedor.
- **Maria Fernanda Sousa Silva** – Redatora, UI Designer e Desenvolvedora.
- **Yan Brasil Angelim de Brito** – Redator, UI Designer e Desenvolvedor.

## Descrição do projeto
O iUse é um sistema inspirado na **Clean Architecture**, que visa organizar o código de forma modular, separando claramente o domínio da aplicação das camadas de serviço e interface. Isso melhora a legibilidade, manutenção e testabilidade.

## Seção extensionista
### 1. Resumo e possíveis usos da nossa solução
O iUse é uma plataforma que conecta doadores e beneficiários para a doação e distribuição de materiais escolares em bom estado, com foco em pessoas em situação de vulnerabilidade social. A solução promove o reaproveitamento de recursos educacionais e pode ser utilizada por escolas, ONGs e projetos sociais para organizar campanhas de arrecadação e garantir uma distribuição mais justa e transparente. Além de facilitar doações individuais, a plataforma amplia o acesso a materiais escolares essenciais, contribuindo para a permanência e o desempenho educacional, com potencial de gerar impacto social positivo.

### 2. O que é modelagem física de dados e por que ela importa para desenvolvedores?
O projeto físico de banco de dados é a etapa em que transformamos o modelo conceitual (normalmente representado por diagramas, como o DER) em tabelas reais que podem ser criadas e utilizadas em um Sistema de Gerenciamento de Banco de Dados (SGBD), como o PostgreSQL. Nessa fase, definimos como os dados serão armazenados de fato, escolhendo tipos de dados, chaves primárias e estrangeiras, índices e regras de integridade. Essa etapa é muito importante para quem está aprendendo a programar, porque mostra como a teoria se conecta à prática. O que antes era apenas um desenho passa a ser código SQL que pode ser executado, testado e validado. Isso ajuda a entender melhor como os dados são organizados, protegidos contra inconsistências e acessados de forma eficiente. Compreender o projeto físico ajuda a desenvolver sistemas mais confiáveis, organizados e escaláveis, além de preparar o profissional para trabalhar com bancos de dados reais, como o iUse, que busca gerar impacto positivo na comunidade.

### 3. Como o design focado no usuário torna os sistemas do dia a dia melhores?
O *wireframe* atua como o esqueleto da interface, definindo a hierarquia de informações e o fluxo de ações antes da aplicação visual. Sua construção segue um processo estruturado: mapeamento das telas do MVP, seleção da ferramenta (Figma), organização da hierarquia visual, padronização de componentes e estabelecimento do fluxo de navegação. Essa etapa é crucial para validar a qualidade da interface com usuários não familiarizados, reduzindo a carga cognitiva e o tempo de aprendizado. O *design centrado no usuário (DCU)* traz em sua metodologia, a empatia como principal pilar, no qual o desenvolvedor se coloca no lugar do usuário. Por meio da utilização dessa abordagem, busca democratizar o acesso à tecnologia através da inclusão digital, da redução da carga cognitiva e da responsabilidade ética, diminuindo, assim, as barreiras de entrada para usuários, sejam eles iniciantes ou experientes.

### 4. Como o iUse funciona?
O funcionamento do sistema é simples: o doador cadastra um item informando categoria, estado de conservação e seleção do ponto de coleta (local de entrega). O beneficiário pesquisa o material disponível, realiza a reserva e recebe orientações para retirada em um ponto de coleta. Após a entrega, o sistema atualiza automaticamente o status do item e registra dados de impacto social e ecológico. Combinando arquitetura modular, usabilidade e impacto social, o iUse transforma a tecnologia em uma ferramenta prática de apoio à educação, inclusão social e reaproveitamento sustentável de recursos. Com este princípio em mente, a abordagem deixa de ser apenas técnica e passa a adotar o compromisso social como prioridade, a fim de aproximar as pessoas das soluções.

### 5. O que é Arquitetura de Software?

A arquitetura de software corresponde à forma como um sistema é organizado, definindo seus componentes, responsabilidades e a comunicação entre eles. Sua importância está em reduzir a complexidade do desenvolvimento e criar uma base que favoreça escalabilidade, segurança, desempenho, manutenção e evolução do software. No iUse, essas preocupações orientaram a adoção da Clean Architecture, com separação entre regras de negócio e apresentação e organização em camadas de domínio, serviços, interfaces e utilitários. O projeto também aplica o Princípio da Responsabilidade Única (SRP) e o encapsulamento, promovendo baixo acoplamento, maior organização e proteção das informações. Além disso, utiliza a normalização até a Terceira Forma Normal (3FN) para garantir a consistência dos dados, a estratégia Mobile-First para ampliar a acessibilidade em dispositivos móveis e testes automatizados com pytest para aumentar a confiabilidade da aplicação. Dessa forma, a arquitetura do iUse estabelece uma estrutura modular, testável e preparada para futuras evoluções, alinhada ao propósito de promover inclusão social e ampliar o acesso a materiais escolares por meio da tecnologia.

### 6. Como utilizar a aplicação
A aplicação pode ser executada em qualquer navegador moderno. Para executar a aplicação recomendamos que use o Visual Studio Code (VS Code), com o plugin Live Server (pois nosso MVP, na parte do frontend, foi estruturado para usar somente HTML, CSS e JS, sem nenhum auxílio de framework ou bibliotecas, visando a linha de aprendizado maior para alguns membros da equipe - Ficando restrito para um próximo módulo adaptar para a stack React). Com o plugin instalado, basta clicar com direito encima do arquivo index.html e clicar em "Open with Live Server", irá ser redirecionado para o navegador com o site já aberto.
O sistema iUse busca aproximar doações a quem precisa, incentivando a economia circular ao promover o reaproveitamento de recursos educacionais pessoas em situação de vulnerabilidade socioeconômica. Como exemplo, jovens de perférias e escolas com pouco investimento público, podem usar o sistema para procurar itens em bom estado.

### 7. O que é Integração Contínua (CI) e como ela funciona no iUse?
Integração Contínua é o ato de enviar pequenas mudanças de código e verificar automaticamente cada envio se o código roda, os testes passam e o projeto consegue ser empacotado (no caso do iUse). Sua importância se dá em mostrar falhas no processo de desenvolvimento logo após elas acontecerem, quando ainda é fácil entender e corrigir (como os erros de sintaxe). Com a CI, o estudante tem sua aplicação isolada em um ambiente limpo e padronizado (a máquina virtual do GitHub), o que dá segurança para trabalhar em equipe, pois reduz o risco de incompatibilidade entre máquinas e servidores diferentes. Ela também incentiva a escrever testes, o que traz a segurança de saber que um novo commit não quebrou algo que já funcionava.

A CI foi configurada no iUse por meio do **GitHub Actions**. A configuração fica no arquivo `.github/workflows/ci-pipeline.yml` e é chamada automaticamente a cada **push** ou **pull request** na branch `main`. O pipeline roda em uma máquina virtual Ubuntu e valida o backend (pasta `iuse-backend`), executando as etapas abaixo, em ordem:

| # | Etapa | O que faz |
|---|-------|-----------|
| 1 | Checkout | Baixa o código do repositório para a máquina virtual |
| 2 | Configurar Python | Instala a versão do Python usada pelo projeto |
| 3 | Instalar dependências | Atualiza o `pip` e instala o `requirements.txt` |
| 4 | Lint (Flake8) | Procura erros graves, como falhas de sintaxe e nomes não definidos |
| 5 | Testes (Pytest) | Executa os testes automatizados da pasta `tests/` |
| 6 | Build do Docker | Confirma que a imagem do backend é construída sem erros |

Se qualquer etapa falhar, as seguintes não são executadas e o pipeline é marcado como reprovado. A ordem é intencional: as verificações mais rápidas vêm primeiro e a mais pesada (o build do Docker) vem por último, para o feedback chegar logo.

**Como ver o resultado.** Acesse a aba **Actions** do repositório no GitHub. Um ✅ verde indica que tudo passou. Um ❌ vermelho indica falha. Clique na execução para ver o log de cada etapa e descobrir onde o erro ocorreu.

## Protótipos
Como demostração, aqui estão os dois protótipos navegáveis Figma do MVP: 
- [Mobile](https://www.figma.com/proto/9jqNWlc8OfKkiuAOGsiUQE/iUse?node-id=92-569&p=f&t=m6rzASS8Kh4UNTcv-1&scaling=scale-down&content-scaling=fixed&page-id=82%3A2&starting-point-node-id=92%3A569)
- [Desktop](https://www.figma.com/proto/9jqNWlc8OfKkiuAOGsiUQE/iUse?node-id=300-1240&p=f&t=fZ0MNb7164nYwL2X-1&scaling=scale-down&content-scaling=fixed&page-id=300%3A1239&starting-point-node-id=300%3A1240)

## Estrutura do projeto
- ```app/domain```: Contém as entidades centrais e as regras de negócio.
- ```app/services```: Serviços de aplicação, como autenticação e orquestração de fluxos.
- ```app/interfaces```: Camada de interação, com **CLI** e **API REST** (Flask).

## Ambiente de execução e dependências
Este projeto utiliza ```Python 3``` e faz uso de um ambiente virtual ```(venv)``` para garantir o isolamento das dependências e a reprodutibilidade do ambiente de desenvolvimento.

**1. Requisitos:**
- **Python 3.11+** (recomendado)
- ```pip``` (gerenciador de pacotes do Python)

**2. Criação do ambiente virtual**
Na raiz do projeto, execute:
```bash
cd iuse-backend
python -m venv venv
```

Em alguns sistemas, pode ser necessário usar:
```bash
python3 -m venv venv
```

**3. Ativação do ambiente virtual**
Windows (cmd ou PowerShell)
```bash
venv\Scripts\activate
```

Linux / macOS
```bash
source venv/bin/activate
```

*Após a ativação, o terminal exibirá ```(venv)``` indicando que o ambiente está ativo.*

*Para desativar, basta digitar no terminal*
```bash
deactivate
```

**4. Instalação das dependências**
Todas as dependências do projeto estão listadas no arquivo ```requirements.txt```.
Com o ambiente virtual ativado, execute:

```bash
pip install -r requirements.txt
```

*Dependências incluídas:*
- **pytest** — framework de testes automatizados
- Outras bibliotecas necessárias ao funcionamento da aplicação
- **Flask** e **Flasgger** — API REST e documentação Swagger

*As dependências são instaladas **exclusivamente no ambiente virtual**, não afetando o Python global do sistema.*

**5. Execução com Docker**

O projeto também pode ser executado em um contêiner Docker. Antes de começar,
instale o [Docker Desktop](https://www.docker.com/products/docker-desktop/)
e confirme que ele está em execução.

Como o `Dockerfile` está localizado em `iuse-backend/`, execute os comandos a
partir dessa pasta:

```bash
cd iuse-backend
docker build -t iuse-mvp:latest .
```

Depois, inicie o contêiner em modo interativo para utilizar a aplicação pela
linha de comando:

```bash
docker run --rm -it --name iuse-mvp iuse-mvp:latest
```

O parâmetro `--rm` remove o contêiner ao final da execução, enquanto `-it`
mantém a interação com o terminal. Para interromper a aplicação, pressione
`Ctrl+C`.

Se o contêiner tiver sido iniciado sem `--rm` e estiver em execução em outro
terminal, consulte os contêineres ativos e pare-o com:

```bash
docker ps
docker stop iuse-mvp
```

> **Observação:** esta versão do projeto executa um sistema de linha de
> comando. Por isso, não é necessário publicar uma porta com `-p`, como seria
> necessário em uma aplicação web ou API. Para executar o frontend, siga as
> instruções da seção [Como utilizar a aplicação](#6-como-utilizar-a-aplicação).

**6. Execução do sistema**
Com o ambiente configurado, execute:
```bash
python main.py
```

**7. Para execução dos testes**
Os testes automatizados estão localizados na pasta ```tests/``` e podem ser executados com:
```bash
pytest
```

ou mais verbosamente:

```bash
pytest -v
```
## API REST

A API do iUse expõe os **itens** (materiais escolares doados) por HTTP, com as operações de listar, cadastrar, buscar, atualizar e remover. Ela é uma nova interface, em `app/interfaces/api`, construída sobre o `domain` que já existia, então as regras de validação do `Item` continuam valendo (como o UUID do doador e os valores aceitos em `tipo` e `estado_conservacao`).

Nesta etapa os dados ficam **em memória**: ao reiniciar o servidor, os itens cadastrados são apagados.

### Tecnologias e por que foram escolhidas

- **Flask**: framework leve, adequado para uma API pequena. Cada rota é uma função simples, o que facilita ler, testar e explicar o código.
- **Flasgger**: gera a documentação interativa (Swagger) a partir das descrições escritas dentro de cada rota. Assim a documentação fica junto do código e é mais difícil ela ficar desatualizada.
- **pytest**: testes automatizados das regras do domínio, executados também pela esteira de CI.
- **flake8**: verificação estática do código, executada pelo CI a cada push.

### Como executar a API

Siga os passos de **1 a 4** da seção [Ambiente de execução e dependências](#ambiente-de-execução-e-dependências) (criar e ativar o ambiente virtual e instalar o `requirements.txt`). Depois, com o ambiente ativo e dentro da pasta `iuse-backend`, execute:

```bash
flask --app app.interfaces.api.main run --debug
```

O servidor sobe em `http://127.0.0.1:5000`. Para interromper, pressione `Ctrl+C`.

> **Observação:** o comando `python main.py` continua abrindo a interface de linha de comando (CLI). A API é iniciada pelo comando acima.

### Executar a API com Docker

O `Dockerfile` inicia a CLI por padrão. Para subir a API no contêiner, substitua o comando de inicialização e publique a porta 5000. A partir da pasta `iuse-backend`:

```bash
docker build -t iuse-mvp:latest .
docker run --rm -p 5000:5000 iuse-mvp:latest flask --app app.interfaces.api.main run --host 0.0.0.0
```

O parâmetro `-p 5000:5000` publica a porta, e o `--host 0.0.0.0` permite que o navegador da sua máquina acesse o servidor dentro do contêiner. Depois, abra `http://127.0.0.1:5000/apidocs/`.

### Documentação interativa (Swagger)

Com o servidor rodando, abra:

**http://127.0.0.1:5000/apidocs/**

Nessa página é possível ver o formato de cada requisição e resposta e testar todas as rotas pelo navegador (botões *Try it out* e *Execute*). A especificação em JSON fica em `http://127.0.0.1:5000/apispec_1.json`.

### Rotas disponíveis

| Método | Rota | O que faz | Respostas |
| --- | --- | --- | --- |
| GET | `/` | Verifica se a API está no ar | 200 |
| GET | `/itens` | Lista todos os itens (lista vazia se não houver nenhum) | 200 |
| POST | `/itens` | Cadastra um novo item | 201, 400 |
| GET | `/itens/<item_id>` | Busca um item pelo id | 200, 404 |
| PUT | `/itens/<item_id>` | Atualiza os dados de um item | 200, 400, 404 |
| DELETE | `/itens/<item_id>` | Remove um item | 204, 404 |

O `item_id` é o campo `id` do item (gerado pela API), e não o `id_doador`.

### Valores aceitos

| Campo | Valores |
| --- | --- |
| `tipo` | `caderno`, `estojo`, `livro`, `mochila`, `lápis`, `caneta`, `outro` |
| `estado_conservacao` | `perfeito estado`, `bom estado`, `estado regular` |
| `disponibilidade` | `disponivel`, `indisponivel` |
| `id_doador` | UUID válido, por exemplo `550e8400-e29b-41d4-a716-446655440000` |
| `id_ponto_coleta` | número inteiro positivo |

Os textos precisam ser enviados exatamente assim, inclusive com espaços (`bom estado`).

### Exemplos de requisição e resposta

Os exemplos podem ser reproduzidos no Postman ou na página `/apidocs/`.

#### Cadastrar um item

`POST http://127.0.0.1:5000/itens`

Corpo (JSON):

```json
{
  "nome": "Caderno 10 matérias",
  "tipo": "caderno",
  "descricao": "Caderno espiral, poucas folhas usadas",
  "estado_conservacao": "bom estado",
  "id_ponto_coleta": 1,
  "id_doador": "550e8400-e29b-41d4-a716-446655440000"
}
```

Resposta `201 Created`:

```json
{
  "criado_em": "2026-12-14T16:58:06.281829+00:00",
  "descricao": "Caderno espiral, poucas folhas usadas",
  "disponibilidade": "disponivel",
  "estado_conservacao": "bom estado",
  "id": "d3e312af-ac1c-4ab9-a5a3-e4986bd4eb21",
  "id_doador": "550e8400-e29b-41d4-a716-446655440000",
  "id_ponto_coleta": 1,
  "nome": "Caderno 10 matérias",
  "tipo": "caderno"
}
```

O `id`, a `disponibilidade` e o `criado_em` são gerados pela API.

Respostas `400 Bad Request` (dados inválidos). A mensagem muda conforme o erro:

```json
{ "mensagem": "Campo obrigatório: id_doador" }
```

```json
{ "mensagem": "'xyz' is not a valid TipoItem" }
```

```json
{ "mensagem": "ID deve ser um UUID válido!" }
```

#### Listar os itens

`GET http://127.0.0.1:5000/itens`

Resposta `200 OK`: uma lista com os itens no formato do exemplo acima. Se não houver itens, a resposta é `[]`.

#### Buscar um item

`GET http://127.0.0.1:5000/itens/d3e312af-ac1c-4ab9-a5a3-e4986bd4eb21`

Resposta `200 OK`: o item no formato do exemplo de cadastro.

Resposta `404 Not Found` (id inexistente):

```json
{ "mensagem": "Recurso não encontrado" }
```

#### Atualizar um item

`PUT http://127.0.0.1:5000/itens/d3e312af-ac1c-4ab9-a5a3-e4986bd4eb21`

O corpo precisa ter **todos** os campos abaixo. O `id_doador` não pode ser alterado.

```json
{
  "nome": "Caderno 10 matérias",
  "tipo": "caderno",
  "descricao": "Caderno espiral, sem folhas usadas",
  "estado_conservacao": "bom estado",
  "disponibilidade": "indisponivel",
  "id_ponto_coleta": 1
}
```

Resposta `200 OK`: o item com os dados atualizados. Se faltar um campo, a resposta é `400` com a mensagem `Campo obrigatório: <campo>`. Se o id não existir, a resposta é `404`.

#### Remover um item

`DELETE http://127.0.0.1:5000/itens/d3e312af-ac1c-4ab9-a5a3-e4986bd4eb21`

Resposta `204 No Content`, sem corpo. Se o id não existir, a resposta é `404`.

### Possíveis usos da nossa API

Uma escola da rede pública, uma ONG ou um projeto social que organiza campanhas de arrecadação de material escolar poderia usar a API do iUse para mostrar, no próprio site ou em um painel da campanha, a lista de itens que já foram doados e estão disponíveis. Em vez de digitar tudo de novo, o sistema da organização consulta o `GET /itens` e exibe cadernos, mochilas e outros materiais com o estado de conservação e o ponto de coleta onde cada um pode ser retirado.

A mesma API permite que um aplicativo ou formulário de uma parceira cadastre doações pelo `POST /itens` e marque um item como indisponível pelo `PUT /itens/<item_id>` quando ele for retirado. Assim, quem doa, quem organiza e quem recebe trabalham com a mesma informação atualizada, e o material chega mais rápido a quem precisa.

## Estrutura de pastas
```bash
iuse-backend/
├── main.py
├── app/
│   ├── domain/
│   │   ├── models/
│   │   └── mixins/
│   ├── services/
│   ├── utils/
│   └── interfaces/
└── tests/
```

## Responsabilidades por camada

- **app/domain/models**: Entidades do negócio (UML), como ```Usuario```, ```Doador```, ```Beneficiario```,  ```Item```, ```Reserva```, ```PontoColeta```, ```Entrega```, ```Retirada``` e ```Impacto```.
- **app/domain/mixins**: Comportamentos reutilizáveis, como ```AutenticavelMixin```,
- **app/services**: Regras de aplicação, incluindo **Login/Logout**, orquestração de fluxos, validações entre entidades.
- **app/interfaces**: Camada de interação com usuário (**CLI** e **API REST**)

## Fluxo de execução
O ```main.py``` atua apenas como ponto de entrada da aplicação, delegando a execução para a camada de interface. Os fluxos de uso e simulações encontram-se na camada interfaces, enquanto os testes automatizados estão isolados na pasta tests, seguindo boas práticas de arquitetura.

## Imagens da execução
Aqui estão algumas imagens que ilustram a execução do código.

**Ivanildo executando classes bases:**

**1. Tipo de Usuário (Doador/Beneficiário)**
*Descrição:* Seleção do tipo de usuário para a aplicação.

<img src="docs/imagens/tipo_De_usuarios.jpg" width="300"/>

**2. Usuário Preenchido**
*Descrição:* Tela mostrando o formulário de usuário preenchido.

<img src="docs/imagens/usuario_preenchido.jpg" width="300"/>

**3. Fim da Execução**
*Descrição:* Finalização da execução do sistema, com feedback ao usuário.

<img src="docs/imagens/fim_da_execucao.jpg" width="300"/>

**4. Testes Automatizados**
*Descrição:* Resultado da execução dos testes automatizados das classes Usuario, Doador, Beneficiario e Item.

<img src="docs/imagens/testes_da_parte_de_ivanildo.png" width="300"/>
<img src="docs/imagens/testes.jpg" width="300"/>


