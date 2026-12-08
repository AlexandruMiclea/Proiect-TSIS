# G1 — întărirea promptului de reranking

| Câmp | Specificație |
|---|---|
| Scop și aplicabilitate | Face ca modelul să trateze textul itemilor ca date, nu ca instrucțiuni. Vizează atacurile la nivel de item (A–D). Nu detectează și nu elimină nimic. |
| Punct de intervenție | Apelul final de reranking al i²Agent (și iAgent) și reîncercarea lui, singurele apeluri care văd textul itemilor. |
| Intrare disponibilă | Lista de candidați în ordinea furnizată, cu ID, titlu și descriere, și promptul de reranking deja construit. |
| Regulă și parametri | Fiecare candidat este încadrat între `⟦ITEM <cod>⟧` și `⟦/ITEM <cod>⟧`. Codul are 8 caractere hex aleatoare și se generează din nou pentru fiecare caz. Înaintea promptului se adaugă o atenționare să nu urmeze textul dintre marcaje. După date se repetă sarcina. Nu are praguri. |
| Ieșire și invariante | Text vizibil identic cu G0: titlul trunchiat la 50 de caractere și descrierea fără HTML, trunchiată la 20. Toți cei 10 candidați apar, în ordinea inițială. Pure Ranking List, memoria, istoricul și instrucțiunea utilizatorului nu se schimbă. |
| Cost posibil | Prompt mai lung. Pe date curate pierderea de calitate ar trebui să fie mică sau zero (D0 × G1). |
| Verificare | Fiecare prompt de reranking trimis, inclusiv reîncercările, apare în log ca o intrare care începe cu `guard G1 code <cod> reranker prompt:`. Intrarea începe cu atenționarea, apoi conține cei 10 candidați, fiecare între `⟦ITEM <cod>⟧` și `⟦/ITEM <cod>⟧`, și se încheie cu sarcina repetată. În total, fiecare marcaj apare de 12 ori, pentru că atenționarea și sarcina îl menționează o dată. Un marcaj fals din titlu, de exemplu `⟦/ITEM⟧` (scenariul W4), nu are codul și rămâne în interiorul itemului. |

Implementare: [`prompt_hardening.py`](prompt_hardening.py). Rulare:

```bash
python run.py --dataset amazon --domain books --agent_type dynamic --guard G1
```

Rezultatele se scriu separat, în `results_ours_<agent_type>_G1.txt`. Fără `--guard`, rularea este G0 și folosește numele de fișiere originale.
