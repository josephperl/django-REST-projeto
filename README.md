# API REST de Anotações (Django + DRF)

## Visão geral

Antes, a aplicação retornava páginas HTML prontas para o navegador.
Agora, ela retorna dados em formato JSON.

Isso permite que a aplicação seja utilizada por diferentes clientes, como frontends separados, aplicações mobile ou ferramentas de teste de API.

---

## Modelos

Os modelos Note, Tag e Fact continuam sendo responsáveis por armazenar os dados no banco.
Eles não mudaram em relação ao projeto anterior, apenas a forma como os dados são entregues foi alterada.

---

## Serializers

O serializer é responsável por converter os dados do banco (objetos Python) em JSON.

Por exemplo, uma nota com id, título e conteúdo é transformada em um objeto JSON com esses mesmos campos, permitindo que outros sistemas consumam essas informações.

---

## Views (API)

As views definem a lógica da API e quais métodos HTTP são aceitos.

No caso da view api_note, ela aceita dois métodos principais:

* GET: busca uma nota específica pelo id e retorna seus dados em JSON
* PUT: recebe novos dados, atualiza a nota no banco e retorna a versão atualizada

---

## Rotas

As rotas definem como acessar a API.

A rota /notes/<id>/ permite acessar uma nota específica, onde o id indica qual nota será buscada ou modificada.

Essa rota é registrada dentro do app e depois incluída no arquivo principal do projeto, tornando a API acessível.

---

## Métodos HTTP

Os principais métodos utilizados são:

* GET: utilizado para buscar dados
* POST: utilizado para criar novos dados
* PUT: utilizado para atualizar dados existentes
* DELETE: utilizado para remover dados

---

## Funcionamento geral

O fluxo da API funciona da seguinte forma:

1. O cliente faz uma requisição para a URL da API
2. A view recebe essa requisição e identifica o método HTTP
3. A view acessa ou modifica os dados no banco
4. O serializer converte os dados para JSON
5. A resposta é enviada de volta ao cliente

---

## Execução

Com o servidor rodando, a API pode ser acessada pelo navegador ou por ferramentas de teste, utilizando as rotas definidas no projeto.
