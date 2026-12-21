# FALHAS — decifra-com-ia

| data | o que quebrou | menor correção | prompt \| infra |
|---|---|---|---|
| 21/12/2026 | `guia-videos.service` estourou o tempo do systemd (rodadas 09:37 e 10:07 mortas) e o vídeo não entrava no guia | rodar `guia_videos.py rodar --repos decifra-com-ia` na janela entre duas rodadas | infra |
| 21/12/2026 | Codex recusou o banner "grade" ("material que facilite a quebra de cifras") | enquadrar como aula de história e lógica nos textos do banner | prompt |
| 21/12/2026 | Decifrador em modo homofônico enchia o texto de "eseses" (nota alta, leitura errada); com ≤26 sinais o modo simples não acertava cifra com 2+ números por letra | penalidade qui-quadrado da frequência das letras + modo homofônico como padrão; teste com texto de ~560 letras | prompt |
| 21/12/2026 | `codex exec` travou 5 min num pedido de uma linha | fechar o stdin (`</dev/null`) | infra |
