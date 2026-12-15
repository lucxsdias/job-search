# Job Search

Painel local de Engenharia de Software em Jaraguá do Sul, SC. Todas as empresas, vagas e candidaturas são fictícias. Não há coleta externa, envio de candidaturas, IA ou Outlook. As configurações são exclusivas para desenvolvimento local.

## Executar no Ubuntu

Na raiz do projeto (`/home/lucas/Documents/radar-de-estagios`), use Python 3.10 a 3.14 e acesso ao PyPI na primeira instalação.

```bash
sudo apt update
sudo apt install -y python3 python3-venv
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py check
python manage.py test
python manage.py runserver
```

Abra http://127.0.0.1:8000/ e use Ctrl+C para encerrar. Nas próximas sessões, basta ativar o ambiente e iniciar o servidor. Após atualizar o código, execute `python manage.py migrate` para aplicar novas migrações.

## Como funciona

A rota raiz em `radar/urls.py` chama `home` em `oportunidades/views.py`. A função agrupa as listas de `dados.py` em `secoes` e passa esse contexto ao template `home.html`. O laço interno atribui cada dicionário a `vaga` e inclui `card.html`, que também contém o diálogo. O primeiro evento de `historico` é o mais recente. Use `url_candidatura` somente para um endereço real e verificado da empresa.

O CSS define a quantidade de colunas. O JavaScript lê esse valor e controla quais cards ficam visíveis em cada seção. O mesmo elemento HTML dialog aparece centralizado no desktop e junto à borda inferior no celular.

## Currículo base

Abra “Currículo” na navegação ou acesse http://127.0.0.1:8000/curriculo/. Preencha os dados que quiser salvar agora. Para registrar um projeto, informe o nome, as tecnologias utilizadas e sua contribuição concreta. O botão “Adicionar projeto” abre mais campos.

A tela usa um formulário Django para os dados do currículo e um conjunto de formulários vinculados para os projetos. Se os dois passarem pela validação, o Django grava tudo na mesma transação no SQLite local (`db.sqlite3`). Cada currículo salvo usa a mesma chave, e os projetos existentes são atualizados pelo identificador que o formulário envia. Após salvar, a tela recarrega os dados do banco e mostra uma confirmação.

## Roteiro de revisão manual

1. Teste em 1366, 1024 e 390 px. Confira três, dois e um card por seção, respectivamente, sem rolagem horizontal da página.
2. Avance uma seção e confira que a outra continua no início. Expanda com “Ver todas” e recolha. Confira se o card inicial da seleção foi preservado.
3. Abra os detalhes do segundo card. Feche pelo botão e repita com Escape. Confira o foco em “Ver detalhes”, a rolagem e a posição da fileira.
4. Repita na outra seção. Confira o histórico, os campos ausentes e a ausência de links externos.
