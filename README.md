# FIAP - Faculdade de Informática e Administração Paulista

<p align="center">
<a href= "https://www.fiap.com.br/"><img src="assets/logo-fiap.png" alt="FIAP - Faculdade de Informática e Admnistração Paulista" border="0" width=40% height=40%></a>
</p>

<br>

# Nome do projeto

## Nome do grupo

## 👨‍🎓 Integrantes: 
- <a href="https://www.linkedin.com/company/inova-fusca">Nome do integrante 1</a>
- <a href="https://www.linkedin.com/company/inova-fusca">Nome do integrante 2</a>

## 👩‍🏫 Professores:
### Tutor(a) 
- Ana Cristina dos Santos
### Coordenador(a)
- André Godoi


## 📜 Descrição

O projeto WorkBalance AI consiste em um assistente digital de bem-estar voltado a trabalhadores e estudantes, que realiza check-ins diários sobre humor, nível de cansaço, horas de sono e sensação de sobrecarga. A partir desses dados, a solução utiliza técnicas de Machine Learning para identificar níveis de risco de estresse e burnout, gerando recomendações simples e práticas, como pausas programadas, organização de rotinas, busca de apoio ou redistribuição de tarefas. A ideia central é usar a tecnologia não como instrumento de vigilância, mas como parceira na promoção da saúde mental e de um ambiente de trabalho mais saudável.

Além disso, o WorkBalance AI foi pensado para respeitar a privacidade e a dignidade dos usuários. Os dados individuais de cada pessoa são protegidos por conceitos de segurança da informação e boas práticas de cybersecurity, ao mesmo tempo em que os gestores podem visualizar apenas indicadores agregados, sem expor relatos pessoais ou respostas sensíveis. Assim, a solução busca equilibrar o uso de dados com responsabilidade ética e alinhamento à LGPD (Lei Geral de Proteção de Dados).

### Desenvolvimento

O WorkBalance AI é uma solução digital focada em bem-estar no contexto do futuro do trabalho. A aplicação funciona como um assistente que realiza check-ins diários com o usuário, por meio de perguntas simples sobre seu estado físico e emocional, como: “Como você está se sentindo hoje?”, “Quantas horas você dormiu na última noite?”, “Como você avalia seu nível de cansaço?” e “Você sente que está sobrecarregado(a) com as demandas atuais?”.

As respostas são registradas em um banco de dados e processadas por modelos de Machine Learning, que classificam o nível de risco de estresse em três categorias: baixo, moderado e alto. Essa classificação é utilizada para gerar recomendações personalizadas, como:

sugestões de pausas e técnicas rápidas de descanso;
alertas para reorganização de tarefas ou conversas com liderança/colegas;
incentivo à busca de apoio profissional, em casos mais críticos.

Para o usuário final, a solução oferece uma interface simples, onde é possível responder ao check-in e visualizar um resumo gráfico de sua evolução ao longo dos dias. Para o contexto organizacional, o WorkBalance AI pode fornecer relatórios agregados (sem dados individuais identificáveis) que mostram tendências de bem-estar da equipe, ajudando as empresas a tomarem decisões mais humanas e sustentáveis.

#### Arquitetura:

A arquitetura proposta para o WorkBalance AI foi pensada para ser simples, mas alinhada às boas práticas de desenvolvimento de sistemas:

#### Camada de Coleta de Dados (Interface)

Pode ser uma interface web, mobile ou mesmo um formulário simples em que o usuário responde diariamente às perguntas de bem-estar.

Inicialmente, a interação será feita via terminal/linha de comando, para focar na lógica de IA e nos dados.

#### Camada de Aplicação (Backend em Python)

Responsável por receber os dados do usuário, salvar no banco e chamar os modelos de Machine Learning.

Implementada em Python, com FastAPI.

#### Camada de Inteligência Artificial

Contém os modelos de Machine Learning (como Árvore de Decisão ou Random Forest)

Esses modelos são treinados previamente com um conjunto de dados simulados e, depois de treinados, são carregados pela aplicação para classificar novos check-ins.

#### Camada de Dados (Banco de Dados)

Banco de dados relacional com tabelas como usuarios, checkins_diarios e metricas_gerais.

Armazena respostas dos questionários, classificações de risco e indicadores agregados.

#### Camada de Segurança (Cybersecurity)

Engloba autenticação e autorização de usuários, bem como políticas de acesso somente a dados agregados para gestores.



## 📁 Estrutura de pastas

Dentre os arquivos e pastas presentes na raiz do projeto, definem-se:

- <b>.github</b>: Nesta pasta ficarão os arquivos de configuração específicos do GitHub que ajudam a gerenciar e automatizar processos no repositório.

- <b>assets</b>: aqui estão os arquivos relacionados a elementos não-estruturados deste repositório, como imagens.

- <b>config</b>: Posicione aqui arquivos de configuração que são usados para definir parâmetros e ajustes do projeto.

- <b>document</b>: aqui estão todos os documentos do projeto que as atividades poderão pedir. Na subpasta "other", adicione documentos complementares e menos importantes.

- <b>scripts</b>: Scripts auxiliares para tarefas específicas do seu projeto. Exemplo: deploy, migrações de banco de dados, backups.

- <b>src</b>: Todo o código fonte criado para o desenvolvimento do projeto ao longo das 7 fases.

- <b>README.md</b>: arquivo que serve como guia e explicação geral sobre o projeto (o mesmo que você está lendo agora).

## 🔧 Como executar o código

*Acrescentar as informações necessárias sobre pré-requisitos (IDEs, serviços, bibliotecas etc.) e instalação básica do projeto, descrevendo eventuais versões utilizadas. Colocar um passo a passo de como o leitor pode baixar o seu código e executá-lo a partir de sua máquina ou seu repositório. Considere a explicação organizada em fase.*


## 🗃 Histórico de lançamentos


* 0.1.0 - 19/11/2025
    

## 📋 Licença

<img style="height:22px!important;margin-left:3px;vertical-align:text-bottom;" src="https://mirrors.creativecommons.org/presskit/icons/cc.svg?ref=chooser-v1"><img style="height:22px!important;margin-left:3px;vertical-align:text-bottom;" src="https://mirrors.creativecommons.org/presskit/icons/by.svg?ref=chooser-v1"><p xmlns:cc="http://creativecommons.org/ns#" xmlns:dct="http://purl.org/dc/terms/"><a property="dct:title" rel="cc:attributionURL" href="https://github.com/agodoi/template">MODELO GIT FIAP</a> por <a rel="cc:attributionURL dct:creator" property="cc:attributionName" href="https://fiap.com.br">Fiap</a> está licenciado sobre <a href="http://creativecommons.org/licenses/by/4.0/?ref=chooser-v1" target="_blank" rel="license noopener noreferrer" style="display:inline-block;">Attribution 4.0 International</a>.</p>


