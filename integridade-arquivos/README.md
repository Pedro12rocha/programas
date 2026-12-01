# Verificação de integridade de arquivos

Cria um inventário local com caminho relativo e hash SHA-256 de cada arquivo regular. Na comparação, identifica arquivos adicionados, modificados e removidos. Links simbólicos são ignorados.

Na pasta do projeto:

```sh
python verificar.py registrar exemplo referencia.json
python verificar.py comparar exemplo referencia.json
```

A primeira comparação indica zero diferenças. Edite o arquivo de exemplo e repita a comparação para ver seu caminho marcado como modificado. Os códigos de saída são 0 para inventário criado ou comparação idêntica, 1 para diferenças e 2 para erro.

Guarde a referência fora da pasta monitorada e limite quem pode alterá-la. O resultado depende da integridade dessa referência e cobre apenas o conteúdo dos arquivos.
