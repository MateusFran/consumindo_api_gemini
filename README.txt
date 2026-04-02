Projeto simples para gerar mensagens com Gemini a partir de um CSV.

Estrutura:
- src/main.py: script principal
- tests/test.py: script auxiliar para listar modelos Gemini
- SDW2023.csv: arquivo de entrada

Como executar:
1) Instale dependencias com Poetry
   poetry install

2) Configure a chave da API em variavel de ambiente
   export GOOGLE_API_KEY="sua_chave_aqui"

3) Execute o script principal
   poetry run python src/main.py

Saida:
- O arquivo SDW2023_with_messages.csv e gerado automaticamente.

Observacoes:
- Evite manter chaves de API direto no codigo.
- Se quiser testar modelos disponiveis, rode:
  poetry run python tests/test.py
