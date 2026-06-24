# Banco de Pessoas — Padrão Command

Pequeno banco de dados de pessoas operado por linha de comando, implementado em Python OO com o padrão de projeto **Command**.

## 19.2 Diferenças entre padrões

### Strategy vs Command

O **Strategy** define uma família de algoritmos intercambiáveis. O objeto sabe *como* fazer algo, e você troca o comportamento em tempo de execução — por exemplo, diferentes formas de ordenar uma lista. O foco é na **variação do algoritmo**.

O **Command** encapsula uma *requisição* como objeto. O foco é em **o que fazer**, não como. Isso permite enfileirar, desfazer (undo) e registrar operações. No Strategy você troca a lógica; no Command você empacota uma ação para executar depois.

### State vs Command

O **State** muda o comportamento de um objeto conforme seu estado interno muda — o objeto se comporta diferente dependendo da situação em que está. A transição entre estados geralmente acontece automaticamente.

O **Command** não depende de estado interno: ele simplesmente encapsula uma ação a ser executada quando chamado. No State o comportamento muda *por causa* do estado; no Command o comportamento é fixo e sempre faz a mesma coisa quando executado.