## Trabalho 02 __ Arquitetura e Organização de Computadores II

**Alunos:** Fernanda P. Souza

# Simulador de Memória Cache

O trabalho consiste na implementação de uma cache simples de um nível (cache L1).

* **Entrada:** `cache_simulator <nsets> <bsize> <assoc> <politicy> <flag_out> filename.bin`
* **Saída:** depende da flag de saída: `flag == 1` (predefinida no enunciado) ou `flag == 0` (formato livre).

Considerando:

* **nsets:** número de conjuntos da cache (número total de conjuntos da cache);
* **bsize:** tamanho do bloco em bytes;
* **assoc:** grau de associatividade (número de vias ou blocos que cada conjunto possui);
* **politicy:** política de substituição, podendo ser Random (R), FIFO (F) ou LRU (L).

# Metodologia

Para a construção da cache, os critérios utilizados foram os mais próximos possíveis do conteúdo apresentado em sala de aula. Inicialmente, foi realizada a verificação dos parâmetros de entrada e, com os valores definidos para a organização da cache, aplicaram-se máscaras de bits para extrair os campos do endereço recebido pelo arquivo binário de entrada (processo semelhante ao utilizado na manipulação de bits em complemento de dois).

* `idx = log2(nsets)`
* `off = log2(bsize)`
* `tag = 32 - idx - off`

Com os tamanhos dos campos já definidos, foi criada a classe **Bloco**, responsável por armazenar o bit de validade, o valor da tag, as informações referentes à política de substituição e os tempos de acesso (apelidados carinhosamente de **"toto"**). As funções relacionadas diretamente ao bloco também estão concentradas nessa classe, realizando operações de carregamento, acesso e reinicialização do bloco.

Com os blocos instanciados, foi criada a classe **SetCache**, responsável por representar um conjunto da cache. Nela, a associatividade entra em ação, organizando os blocos de acordo com o número de vias definido. Também são implementadas funções para verificar a ocupação dos blocos (blocos livres ou ocupados) e localizar um bloco correspondente a uma determinada tag. Por questão de organização, optou-se por separar a implementação das políticas de substituição em um arquivo próprio, denominado **politicy**.

* **LRU:** substitui o tempo do último acesso pelo tempo atual;
* **FIFO:** o primeiro bloco que entra é o primeiro a ser substituído;
* **Random:** seleção aleatória utilizando a biblioteca padrão da linguagem.

**Obs.:** a atualização dos tempos ocorre apenas quando um bloco é carregado na cache ou quando ocorre um acesso a ele.

No arquivo **cache** é onde toda a lógica do simulador é centralizada, deixando a `main` responsável apenas pela criação da cache e pelo início da execução. Nessa etapa, são lidos os endereços presentes no arquivo `.bin`, incrementando o contador de tempo (**toto**) a cada acesso. Em seguida, o endereço é particionado em **tag**, **índice** e **offset**, permitindo identificar o conjunto correspondente e realizar a busca pela tag nas vias daquele conjunto.

Ao realizar a busca, existem dois cenários possíveis: o bloco é encontrado, caracterizando um **hit**, ou não é encontrado, caracterizando um **miss**.

No caso de **hit**, incrementa-se o contador de acertos nas estatisticas e atualizam-se as informações necessárias para a política de substituição. Já no caso de **miss**, incrementa-se o contador geral de falhas e o acesso é classificado em um tipo específico. Inicialmente, verifica-se se existe algum bloco vazio no conjunto correspondente. Caso exista, o criterio adotado é classificar em **miss compulsório**, sendo o bloco carregado e atualizado o numero de blocos ocupados da cache. Caso não exista bloco livre, compara-se a quantidade de blocos ocupados com a capacidade total da cache: se ainda houver espaço disponível em outros conjuntos, o miss é classificado como **miss de conflito**; caso toda a cache já esteja ocupada, trata-se de um **miss de capacidade**. Após essa classificação, a política de substituição definida é utilizada para selecionar o bloco que será substituído.

# Representação

A representação da saída segue o especificado no enunciado da atividade.

* **flag_saida = 0:** formato livre, podendo conter textos e rótulos (*labels*) para facilitar a visualização;
* **flag_saida = 1:** apresenta apenas os dados solicitados no enunciado:

  * Total de acessos;
  * Taxa de hit;
  * Taxa de miss;
  * Taxa de miss compulsório;
  * Taxa de miss de capacidade;
  * Taxa de miss de conflito.
