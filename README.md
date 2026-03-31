# -SO-Lista4-Modularização-Arquivos
Exercícios sobre modularização e manipulação de arquivos propostas na Lista 4 da matéria Sistemas Operacionais

<h2>1. Baseado no Ex. 34</h2>
<ol>
  <li>Criar no Linux a pasta <code>/tmp/exercicios</code>
    <ul>
      <li>Assegurar que ela tem permissão 744 (Fazer em Python)</li>
    </ul>
  </li>
  <li>Declarar como globais, as variáveis:
    <ul>
      <li><code>valor: int = 0</code></li>
      <li><code>dir: str = ‘’</code></li>
      <li><code>arq: str = ‘’</code></li>
      <li><code>arq: str = ‘’</code></li>
    </ul>
  </li>
  <li>Um procedimento <code>main()</code> que:
    <ul>
      <li>Use <code>valor</code> como global</li>
      <li>Inicie uma variável <code>contador</code> e uma variável <code>result</code>, locais</li>
      <li>Peça ao usuário um valor entre 1 e 10</li>
      <li>Chame 10 vezes a função <code>mult(vlr, tab)</code>, passando o valor e o contador como parâmetros</li>
      <li>O retorno da função deve ser retornado para a variável <code>result</code></li>
      <li>Dentro da estrutura de repetição, chamar o procedimento <code>grava(c, rslt)</code>, passando o contador e o result como parâmetros</li>
    </ul>
  </li>
  <li>A função <code>mult</code>:
    <ul>
      <li>Recebe o valor passado pelo usuário e o contador</li>
      <li>Declara uma variável local <code>res</code>, que recebe a multiplicação de <code>vlr</code> e <code>tab</code> e é a variável de retorno da função</li>
    </ul>
  </li>
  <li>O procedimento <code>grava</code>:
    <ul>
      <li>Recebe como parâmetros o contador da estrutura de repetição e o resultado da multiplicação</li>
      <li>Usa <code>dir</code> e <code>arq</code> como globais, com <code>dir = ‘/tmp/exercicios’</code> e <code>arq = ‘ex34.txt’</code></li>
      <li>Declara <code>file</code>, <code>tipo</code>, <code>enc</code> e <code>linha</code> como <code>str</code> vazios</li>
      <li>A variável <code>linha</code> deve receber <code>str(rslt)</code> concatenado com uma quebra de linha <code>‘\n’</code></li>
      <li>Verificar se o diretório existe e é diretório; se verdadeiro, verificar se o arquivo existe (definir tipo da operação: <code>w</code> ou <code>a</code>)</li>
      <li>Só pode mudar o tipo para <code>‘a’</code> se <code>c</code> for maior que 0</li>
      <li>Gravar a linha no arquivo</li>
    </ul>
  </li>
</ol>

<h2><strong>2.</strong> Baseado no Ex. 21</h2>
<ol>
  <li>Criar no Linux a pasta <code>/tmp/exercicios</code>
    <ul>
      <li>Assegurar que ela tem permissão 744 (Fazer em Python)</li>
    </ul>
  </li>
  <li>Declarar como globais, as variáveis:
    <ul>
      <li><code>nome: str = ‘’</code></li>
      <li><code>nota1, nota2, nota3, nota4, valor_media</code> → <code>float</code></li>
      <li><code>dir: str = ‘’</code></li>
      <li><code>arq: str = ‘’</code></li>
    </ul>
  </li>
  <li>Um procedimento <code>main()</code> que:
    <ul>
      <li>Inicie uma variável <code>contador</code>, local</li>
      <li>Chame 5 vezes o procedimento <code>entrada</code></li>
    </ul>
  </li>
  <li>O procedimento <code>entrada</code>:
    <ul>
      <li>Usa os globais <code>nome</code>, <code>nota1</code>, <code>nota2</code>, <code>nota3</code>, <code>nota4</code> e <code>valor_media</code></li>
      <li>Pede a entrada do nome e das notas</li>
      <li>Chama a função <code>med(n1, n2, n3, n4)</code> que calcula e retorna a média aritmética</li>
      <li>Exibe em console a média</li>
      <li>Chama o procedimento <code>cadastro(nm, nt1, nt2, nt3, nt4, vlr_med)</code></li>
    </ul>
  </li>
  <li>A função <code>med</code>:
    <ul>
      <li>Recebe como parâmetros as 4 notas</li>
      <li>Inicializa uma variável local <code>media</code> (float), que recebe o cálculo da média aritmética das notas e será o retorno da função</li>
    </ul>
  </li>
  <li>O procedimento <code>cadastro</code>:
    <ul>
      <li>Recebe o nome do aluno, as 4 notas e a média como parâmetros</li>
      <li>Declara <code>linha</code> como <code>str</code> e usa <code>arq</code> e <code>dir</code> como globais (<code>dir = ‘/tmp/exercicios’</code> e <code>arq = ‘ex21.txt’</code>)</li>
      <li>A variável <code>linha</code> deve concatenar nome, todas as notas e a média, separados por <code>‘;’</code> e com <code>‘\n’</code> ao final</li>
      <li>As variáveis numéricas devem ser convertidas para <code>str</code></li>
      <li>Chamar o procedimento <code>escreveArq(caminho, arquivo, linha_arq)</code></li>
    </ul>
  </li>
  <li>A função <code>escreveArq</code>:
    <ul>
      <li>Recebe como parâmetros o nome do diretório, o nome do arquivo e a linha concatenada</li>
      <li>Declara <code>file</code>, <code>tipo</code> e <code>enc</code> como <code>str</code> vazios</li>
      <li>Verifica se o diretório existe e é diretório; se verdadeiro, verificar se o arquivo existe (definir tipo da operação: <code>w</code> ou <code>a</code>)</li>
      <li>Grava no arquivo o conteúdo da variável <code>linha_cad</code></li>
    </ul>
  </li>
</ol>
