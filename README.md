# 🛒 Gerenciador de Compras em Python

Este é um projeto simples em Python que implementa um **Gerenciador de Compras** utilizando uma classe para organizar a lógica de adicionar, remover e listar itens.

O programa é executado no terminal e oferece um menu interativo para o usuário gerenciar sua lista.

## ✨ Funcionalidades

O sistema de gerenciamento de compras oferece as seguintes opções no menu:

* **[1] Adicionar:** Permite inserir um novo item na lista de compras.
* **[2] Remover:** Permite remover um item da lista informando seu índice (posição numérica).
* **[3] Listar:** Exibe todos os itens da lista de compras com seus respectivos índices.
* **[0] Encerrar:** Finaliza a execução do programa.

## ⚙️ Como Executar

### Pré-requisitos
Você precisa ter o **Python 3** instalado em sua máquina.

### Execução

1.  Salve o arquivo `GerenciadorDeCompras.py` em um diretório.
2.  Abra o terminal ou prompt de comando neste diretório.
3.  Execute o seguinte comando:

    ```bash
    python GerenciadorDeCompras.py
    ```

4.  O menu interativo será exibido, e você poderá começar a gerenciar sua lista de compras.

## 📁 Estrutura do Projeto

* `GerenciadorDeCompras.py`: Contém a classe `GerenciadorDeCompras` e o bloco de execução principal (`if __name__ == '__main__':`) que inicializa o objeto da lista de compras e chama o método `menu()` para iniciar a aplicação.

---

## 🛠️ Detalhes da Implementação

* **Orientação a Objetos:** A funcionalidade é encapsulada na classe `GerenciadorDeCompras`.
* **Lista de Compras:** A lista é armazenada como um atributo interno (`self._lista_de_compras`) da classe.
* **Menu Interativo:** O método `menu()` utiliza um *loop* infinito (`while True`) para manter o programa em execução até que o usuário escolha a opção de encerrar.
* **Tratamento de Erros:** O código inclui tratamento de exceções (`try-except`) para validar a entrada do usuário ao escolher uma opção do menu ou ao tentar remover um item da lista, garantindo que apenas números inteiros sejam processados.