# Documentação Law’s

### Visão do sistema, operação e manual do usuário

**Revisão do documento:** 2 de dezembro de 2026

**Base:** código e configurações presentes no repositório nesta data

**Formato:** aplicação web para profissionais do Direito e portal de clientes

## 1. Visão geral

Law’s é um sistema web para apoiar a organização da rotina de um escritório jurídico. A interface reúne cadastro de clientes, registro de processos, agenda, arquivo próprio de jurisprudências e um portal de comunicação e documentos para clientes.

## 2. Onde o sistema funciona

### Acesso pela web

O Law’s é acessado em um navegador atualizado com conexão à internet. O frontend é composto por páginas HTML, folhas de estilo e módulos JavaScript.

### Serviços usados

| **Parte** | **Responsabilidade no sistema** |
| --- | --- |
| Navegador | Exibe homepage, login, painel e telas dos módulos. Executa HTML, CSS e JavaScript. |
| GitHub Pages | Hospedagem estática configurada para publicar a pasta app/. |
| Firebase Authentication | Autentica profissionais pelas opções Google e GitHub. |
| Cloud Firestore | Guarda perfis, clientes, processos, compromissos, jurisprudências, portais, mensagens e notificações. |
| Firebase Storage | Guarda anexos dos registros e documentos trocados pelo portal do cliente. |
| GitHub Actions | Publica o frontend e executa os workers de consulta DataJud configurados por cron. |
| DataJud do CNJ | Fonte externa consultada pelo worker para os processos que o advogado escolhe monitorar. |

O frontend se conecta diretamente ao Firebase usando o SDK JavaScript.

### Mapa dos arquivos

| **Caminho** | **Conteúdo** |
| --- | --- |
| app/index.html | Homepage pública. |
| app/login.html e app/js/login.js | Entrada com Google/GitHub e abertura do painel depois do login. |
| app/painel.html | Painel autenticado, navegação para os módulos, itens recentes e menu da conta. |
| app/clientes.html, app/perfil-cliente.html | Lista, pesquisa e perfil de clientes. |
| app/processos.html | Registros de processos, anexos, monitoramento DataJud e notificações. |
| app/jurisprudencias.html | Registros próprios de jurisprudências e arquivos. |
| app/agenda.html | Calendário, compromissos, lembretes e anotações. |
| app/portal-cliente-advogado.html, app/portal-cliente.html, app/processo-cliente.html | Gestão do portal pelo advogado e acesso do cliente por código. |
| app/perfil-advogado.html | Dados do perfil e preferências. |
| app/css/styles.css | Estilos das páginas e dos temas. |
| app/js/ | Lógica dos módulos, autenticação, dados, arquivos e navegação. |
| firestore.rules, storage.rules | Regras de acesso a documentos e arquivos. |
| worker/ | Scripts Node.js para consulta inicial e atualizações DataJud. |
| .github/workflows/ | Publicação Pages e execução agendada dos workers. |

## 3. O que o sistema faz

### Clientes

O profissional cadastra nome, CPF, RG e telefone, pesquisa os registros e abre um perfil individual. O perfil permite atualizar esses dados, guardar anotações e consultar processos e próximos compromissos associados. Também pode ser usado para criar e administrar a área do cliente.

### Processos

O profissional registra número, cliente, área, status, descrição e um anexo opcional. Pode pesquisar registros e abrir, editar ou excluir um processo. Na ficha do processo, pode ativar separadamente o acompanhamento DataJud informando o número CNJ e o tribunal. Se as consultas externas estiverem configuradas e disponíveis, a tela pode exibir metadados, movimentações e notificações.

### Jurisprudências

O usuário cadastra título, tribunal, descrição e, opcionalmente, um arquivo PDF, DOC ou DOCX. Pode pesquisar, consultar, editar e excluir esses registros.

### Agenda

O calendário mensal permite registrar compromissos, lembretes ou anotações com data e horário. O usuário pode adicionar descrição e vincular um cliente, se desejar. A tela também mostra compromissos futuros.

### Portal do cliente

O advogado pode gerar um código de acesso para um cliente, atualizar no portal a lista e o status dos processos vinculados, escolher o contexto de uma conversa, enviar mensagens e disponibilizar documentos. O cliente usa o código para consultar os processos e mensagens, baixar documentos do advogado e enviar documentos de volta. O portal oferece uma conversa geral e conversas associadas a processos.

### Painel, recentes e perfil

O painel abre clientes, jurisprudências, calendário e processos. A seção Recentes mantém até 30 itens únicos de clientes, processos e jurisprudências acessados. Essa lista é armazenada no navegador, separada por conta, e não é sincronizada entre dispositivos.

O perfil permite salvar nome, telefone, OAB e escritório, além de preferências de aparência. As opções de notificação de processos e lembretes da agenda são armazenadas, mas o código atual não as usa para alterar o comportamento desses recursos. A opção de tema escuro, por sua vez, é aplicada pela interface.

## 4. Como os dados circulam

1. A pessoa abre a homepage no navegador.

1. Ao clicar em Entrar, escolhe autenticar com Google ou GitHub pelo Firebase Authentication.

1. Após o login, o painel e os módulos leem e gravam dados no Cloud Firestore.

1. Anexos pessoais e documentos do portal são enviados ao Firebase Storage.

1. Quando um processo é cadastrado para monitoramento, workers executados pelo GitHub Actions consultam o DataJud e atualizam movimentações e notificações no Firestore.

As coleções principais do Firestore incluem usuarios, clientes, processos, calendario, jurisprudencias, processos_monitorados, notificacoes_usuario e portais_cliente. Os registros do profissional são associados ao identificador da conta autenticada.

## 5. Manual do usuário

### 5.1 Entrar e abrir o painel

1. Abra a homepage do Law’s no navegador.

1. Clique em Entrar ou Organizar minha rotina.

1. Na tela de login, selecione Continuar com Google ou Continuar com GitHub e conclua a autenticação no provedor escolhido.

1. Após a autenticação, o sistema abre o painel.

1. No painel, escolha Clientes, Processos, Calendário ou Jurisprudências.

Se você é cliente do escritório, use a opção Sou cliente na tela de login e informe o código recebido do advogado. Essa opção abre o portal do cliente; não cria uma conta Google ou GitHub para o cliente.

### 5.2 Cadastrar e administrar clientes

1. No painel, abra Clientes.

1. Clique em Adicionar novo cliente.

1. Informe nome, CPF, RG e telefone e salve.

1. Selecione um cliente na lista para abrir o perfil.

1. No perfil, edite os dados e use Salvar alterações. Para anotações, escreva no campo Anotações e clique em Salvar anotações.

1. Use a pesquisa para filtrar a lista; os botões alfabéticos ajudam a ir até os nomes pela inicial.

1. No perfil, consulte processos vinculados e próximos compromissos. Para excluir um registro, use Excluir cliente e confirme a ação.

**Área do cliente:** no perfil do cliente, abra Gerenciar área do cliente. Se ainda não existir um portal, clique em Gerar código seguro. Copie o código e forneça-o diretamente ao cliente por um canal apropriado. Não publique o código: ele funciona como credencial de acesso ao portal.

### 5.3 Cadastrar e acompanhar processos

1. No painel, abra Processos e clique em Adicionar processo.

1. Preencha número do processo, cliente, área, status e descrição.

1. Se necessário, anexe PDF, DOC ou DOCX e salve.

1. Use a pesquisa para localizar processos por número, cliente, área ou status. Clique em um registro para abrir os detalhes; use Editar ou Excluir conforme necessário.

1. Para acompanhar movimentações pelo DataJud, localize a seção Acompanhamento DataJud no registro. Informe um número CNJ válido e o tribunal e clique em Monitorar via DataJud.

1. A consulta inicial pode aguardar a execução do worker agendado. Depois da consulta, a ficha pode exibir classe, assunto, órgão julgador e o botão Ver movimentações.

1. Use o botão de notificações na tela de processos para consultar avisos de movimentações novas.

O acompanhamento depende da integração estar operacional: o repositório precisa ter os segredos exigidos nos GitHub Actions e a API DataJud precisa responder. A página também aceita processos sem monitoramento DataJud.

### 5.4 Guardar jurisprudências

1. No painel, abra Jurisprudências e clique em Adicionar jurisprudência.

1. Informe título, tribunal e descrição. Um arquivo PDF, DOC ou DOCX pode ser anexado.

1. Salve o registro.

1. Pesquise pelo texto disponível na ficha para filtrar seus próprios registros.

1. Abra um registro para consultar ou editar. Para excluir, use Excluir e confirme.

Essa área é um arquivo de jurisprudências cadastrado pelo usuário. Ela não busca decisões em tribunais ou em outros acervos.

### 5.5 Organizar compromissos na agenda

1. No painel, abra Calendário.

1. Use as setas para mudar o mês, Hoje para retornar à data atual e selecione um dia no calendário.

1. Clique em Adicionar à agenda.

1. Informe título e horário. Escolha Compromisso, Lembrete ou Anotação.

1. Opcionalmente, vincule um cliente e adicione detalhes.

1. Clique em Salvar compromisso. Os próximos compromissos também aparecem na lista abaixo do calendário.

1. Abra um compromisso para editar ou use a ação de exclusão e confirme.

Os lembretes são registros visíveis na agenda. A implementação atual não envia lembretes externos nem sincroniza eventos com outro calendário.

### 5.6 Usar o portal como advogado

1. Abra o perfil do cliente e entre em Gerenciar área do cliente.

1. Gere e compartilhe o código de acesso. Se já existe um portal, o código existente aparece na tela.

1. Use o seletor de contexto para trabalhar na conversa geral ou em um processo do cliente.

1. Para atualizar os status exibidos no portal, clique em Atualizar status. A lista usa os processos registrados no Law’s.

1. Escreva uma mensagem e clique em Enviar mensagem.

1. Use Documentos para o cliente para disponibilizar arquivos e consulte Documentos enviados pelo cliente e Histórico de arquivos para ver o que foi compartilhado.

1. Os arquivos podem ser baixados; os documentos disponibilizados pelo advogado também podem ser excluídos na gestão do portal.

### 5.7 Usar o portal como cliente

1. Na tela de login do Law’s, escolha Sou cliente.

1. Informe o código fornecido pelo advogado e clique em Acessar.

1. Selecione conversa geral ou um processo para ver o contexto correspondente.

1. Consulte o status do processo, leia as mensagens e baixe os documentos disponibilizados.

1. Para enviar um documento, selecione o arquivo e use a ação de envio. O arquivo precisa ter menos de 10 MB e ser de tipo aceito pelas regras de armazenamento.

1. Use Sair para remover o código salvo nesta sessão do navegador.

O código do portal fica guardado no sessionStorage enquanto a sessão do navegador estiver ativa. Quem tiver o código pode acessar o conteúdo daquele portal; compartilhe-o somente com o cliente correspondente.

### 5.8 Perfil, preferências e saída

No menu da conta no painel, abra Perfil para salvar dados profissionais. A área Preferências permite gravar opções de notificações, lembretes e tema. Como explicado acima, somente a opção de tema tem efeito ligado no código atual. Para sair da conta do advogado, use Sair no menu. O sistema encerra a sessão e retorna à homepage pública.

### 5.9 Itens recentes

No painel, use Recentes para retomar fichas de clientes, processos ou jurisprudências abertas anteriormente. A lista tem limite de 30 itens e fica no armazenamento local do navegador; limpar os dados do navegador ou usar outro dispositivo pode remover ou não mostrar essa lista.

## 6. Segurança e privacidade operacional

As regras do Firestore restringem leitura e escrita dos registros pessoais ao identificador da conta autenticada. Regras do Storage restringem os arquivos do espaço de usuário à própria conta. Os documentos do portal são organizados por código e por origem, advogado ou cliente.

O código do portal é uma credencial de acesso. O cliente não entra com a conta de advogado: a leitura do conteúdo do portal depende do código. Trate-o como informação confidencial e entregue-o diretamente ao destinatário correto. O repositório não apresenta uma função visível para revogar ou trocar um código já gerado.

Não cadastre dados além do necessário para o trabalho. O projeto não inclui, nesta versão, fluxo de exportação integral, cópia de segurança pelo usuário ou exclusão completa da conta e de todos os dados associados.

## 7. Operação, publicação e dependências

### Publicar o frontend

O workflow deploy-pages.yml empacota ./app e publica via GitHub Pages. A branch configurada é dev; alterações fora de app/** não iniciam publicação automaticamente, exceto se o workflow for executado manualmente. A URL de cada implantação é apresentada no resultado da execução e no ambiente github-pages do GitHub Actions.

Para testar localmente, sirva app/ por HTTP em vez de abrir os arquivos com o protocolo file://, pois o frontend usa módulos JavaScript. Em uma máquina com Python instalado, execute no diretório do repositório: python -m http.server 8000 --directory app; depois abra http://localhost:8000. A aplicação ainda depende de internet e dos serviços Firebase configurados.

### Workers DataJud

O workflow processar-novos-processos.yml roda a cada 15 minutos e também pode ser iniciado manualmente. Ele processa a consulta inicial dos processos que aguardam monitoramento. O workflow consultar-movimentacoes.yml roda a cada seis horas e consulta processos ativos. Ambos dependem dos secrets FIREBASE_SERVICE_ACCOUNT e DATAJUD_API_KEY configurados no repositório. Os valores não devem ser incluídos neste documento ou no código-fonte.

### Configurações externas necessárias

- Ativar Google e GitHub como provedores no Firebase Authentication.

- Autorizar o domínio de publicação no Firebase Authentication.

- Criar/configurar Firestore e Storage e publicar as regras correspondentes.

- Configurar os dois secrets do worker no GitHub Actions se o acompanhamento DataJud for usado.

- Manter as chaves e credenciais privadas fora do frontend e do repositório.

## 8. Limitações conhecidas nesta revisão

- O endereço exato do GitHub Pages e o resultado da implantação atual não estão registrados no checkout local; devem ser verificados no GitHub.

- A área de jurisprudências é um arquivo local da conta, não um mecanismo de busca jurídica externa.

- A agenda não importa nem exporta eventos do Google Calendar.

- As preferências de notificação e lembrete são gravadas, mas não alteram o comportamento no código atual.

- O monitoramento DataJud depende dos secrets, da execução do workflow e da disponibilidade do serviço externo.

- O código atual não inclui backup/exportação completa nem encerramento de conta com remoção integral dos dados.

- A pasta Data Connect contém exemplos e schema, mas não participa do fluxo de dados usado pelas páginas atuais.

## 9. Solução de problemas

| **Situação** | **O que verificar** |
| --- | --- |
| O login não abre ou retorna erro | Verifique internet, provedor habilitado no Firebase Authentication e domínio autorizado. Tente novamente com Google ou GitHub. |
| O usuário volta à homepage ao abrir uma área | A área exige autenticação. Clique em Entrar na homepage e conclua a autenticação antes de abrir o painel. |
| Um registro não aparece | Confirme que entrou com a mesma conta usada para criá-lo. Os registros pessoais são separados pelo identificador da conta. |
| A ficha DataJud não mostra movimentações | Confirme número CNJ e tribunal; verifique se os dois secrets estão configurados e se os workflows executaram; o serviço externo pode não localizar ou não retornar dados. |
| Um cliente não consegue acessar o portal | Gere/confirme o código no perfil do cliente e confira se ele foi digitado corretamente. O código é específico daquele portal. |
| Um arquivo do portal não envia | Confirme o tamanho inferior a 10 MB e use PDF ou imagem com tipo MIME aceito. Verifique a conexão. |
| A página fica vazia quando aberta como arquivo local | Sirva app/ por HTTP e confirme que o navegador tem acesso à internet para carregar os módulos Firebase. |

## 10. Glossário

| **Termo** | **Significado neste sistema** |
| --- | --- |
| Firebase Authentication | Serviço que valida a conta Google ou GitHub usada pelo advogado. |
| Cloud Firestore | Banco de dados de documentos usado pelas páginas da aplicação. |
| Firebase Storage | Serviço de armazenamento de arquivos e anexos. |
| DataJud | Serviço público do CNJ consultado pelos workers para dados e movimentações de processos monitorados. |
| Número CNJ | Identificador de processo no padrão nacional usado para validar o monitoramento DataJud. |
| GitHub Pages | Hospedagem estática de páginas web publicada a partir do repositório. |
| GitHub Actions | Serviço que executa workflows de publicação e tarefas agendadas. |
| OAuth | Fluxo de autenticação que permite entrar usando uma conta Google ou GitHub. |
