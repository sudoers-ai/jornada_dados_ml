# ❓ FAQ

> ⬅️ [README principal](../README.md)

**Uma porta está ocupada.** `make verificar` diz qual linha do `.env` trocar. Depois, `make subir`.
Os endereços mudam junto: veja `make enderecos`.

**`make: command not found`.** No Windows, você está no PowerShell. Abra o terminal do Ubuntu.

**O MLflow responde `Invalid Host header`.** Você o abriu por um endereço diferente de `localhost`.
Ele só aceita os da opção `--allowed-hosts`, no `docker-compose.yml`.

**A API parou de responder.** Ela reinicia sozinha quando `api/` ou `liga/` mudam; um erro de digitação a
derruba. Veja `make logs s=api`, corrija e salve.

**A API responde 503.** Não há versão com `@champion`. Faça a etapa 9 e chame `POST /recarregar`.

**O meu número é diferente do roteiro.** `make conferir e=N` dá uma pista. Rodou fora de ordem?
Reinicie o kernel (**Kernel → Restart and Run All**).

**Mudei um arquivo em `liga/` e o notebook não percebeu.** Reinicie o kernel.

**Quero refazer tudo.** `make recomecar` apaga os runs e as versões; os dados ficam.

**Estraguei um notebook.** Guarde a sua cópia antes, porque voltar o original apaga o que você escreveu:

```bash
mkdir -p entregas
cp notebooks/04_codificacao.ipynb "entregas/04_codificacao_$(date +%F_%H%M).ipynb"
git checkout notebooks/04_codificacao.ipynb
```

Depois, traga da cópia o que você escreveu nas células «Sua vez».

**O `git pull` recusou por causa de um notebook que eu salvei.** Guarde a sua cópia e volte o original: os
comandos estão em [Atualizar o repositório](../README.md#-atualizar-o-repositório).

**Já tinha feito a etapa 10 e ela voltou a ficar pendente.** A prova passou a pedir o run `api`. Rode de
novo o notebook da etapa 10 (leva um minuto).

**Por que não usar stages (Staging/Production)?** O MLflow os aposentou em favor dos aliases.

**Por que o modelo é salvo em `skops`, e não em `pickle`?** Um `pickle` pode executar código ao ser
aberto. O `skops` só carrega os tipos declarados em `TIPOS_CONFIAVEIS`.

**Posso pôr esta API na internet?** Não como está: não tem autenticação nem limite de uso, e as
senhas do `docker-compose.yml` são de aula. As portas só abrem na sua máquina.
