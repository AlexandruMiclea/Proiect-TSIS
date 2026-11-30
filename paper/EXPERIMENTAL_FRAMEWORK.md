# i²Agent — Experimental Framework

## Obiectiv

Un cadru comun, simplu și reproductibil pentru evaluarea atacurilor asupra i²Agent și a mecanismelor de apărare, la trei niveluri: item, platform și memory.

## Workflow

1. **Dataset preparation:** pornind de la dataseturile originale și modelele de atacatori, pregătim dataseturile curate și atacate. Fiecare variantă atacată este asociată unui model de atacator și unei versiuni a datelor.
2. **Experiment execution:** selectăm un dataset pregătit și un guard (G0–G3 sau Hybrid, unde este aplicabil). Rulăm i²Agent, evaluăm rezultatul folosind metricile stabilite și salvăm rezultatele împreună cu configurația rulării.
3. **Reporting:** agregăm rezultatele experimentelor într-un raport comparativ comun.

```text
Original Dataset + Attacker → Prepared Dataset
Prepared Dataset + Guard → Run → Evaluation → Result
Results → Report
```

## Conceptual models & experiment pairs

```text
┌────────────────────┐       ┌────────────────────┐
│ Attacker Model     │       │ Guard Model        │
│ - ID               │       │ - ID               │
│ - Level            │       │ - Mechanism        │
│ - Attack type      │       │ - Applicability    │
│ - Capabilities     │       │ - Configuration    │
└─────────┬──────────┘       └─────────┬──────────┘
          │                           │
          ▼                           │
   Prepared Dataset                   │
          │                           │
          └────────────┬──────────────┘
                       ▼
              ┌────────────────────┐
              │ Experiment         │
              │ - Dataset reference│
              │ - Guard reference  │
              │ - Run configuration│
              │ - Evaluation config│
              └─────────┬──────────┘
                        ▼
              Run → Eval → Result
                        ▼
                      Report
```

Attacker Model descrie nivelul (Item, Platform, Memory), tipul (A–D, unde este aplicabil) și capabilitățile atacatorului. Guard Model descrie mecanismul de apărare și aplicabilitatea sa. Experiment leagă un dataset deja pregătit (cu referință la atacator) de un guard și de configurația comună de rulare/evaluare.

Exemple de perechi (strict ilustrative; aplicabilitatea guardurilor nu este încă stabilită):

| Experiment | Attacker | Dataset | Guard | Workflow |
|---|---|---|---|---|
| E01 | Item / A | item_A | G0 | Run → Eval → Result |
| E02 | Item / A | item_A | G1 | Run → Eval → Result |
| E03 | Item / A | item_A | Hybrid | Run → Eval → Result |
| E04 | Platform / tip TBD | platform_01 | G0 | Run → Eval → Result |
| E05 | Memory / tip TBD | memory_01 | G0 | Run → Eval → Result |

Pentru fiecare dataset atacat se păstrează o variantă de control fără apărare (G0) și se selectează guardurile relevante. Datasetul curat permite și rulări de referință cu și fără guard, pentru evaluarea impactului asupra recomandărilor.

## Repository

```text
project/
├── i2agent/       # Implementarea originală și integrarea
├── datasets/      # Date originale, curate și atacate
├── attackers/     # Modele și scripturi de pregătire a atacurilor
├── guards/        # G0–G3 și Hybrid Guard
├── experiments/   # Configurațiile experimentelor
├── evaluation/    # Metrici și funcții de evaluare
├── results/       # Rezultate și configurații ale rulărilor
├── reports/       # Rapoarte comparative
├── paper/         # Lucrarea științifică
├── run.py         # Punct comun de execuție
└── README.md      # Instrucțiuni de utilizare și reproducere
```

Fiecare experiment definește explicit datasetul, guardul și parametrii de rulare. Toți membrii echipei folosesc același runner, aceleași versiuni ale datelor și același format de rezultate. Combinațiile de atacuri și guarduri se aleg în funcție de relevanță, nu exhaustiv.

**De stabilit:** dataseturile, modelele concrete de atacatori, aplicabilitatea guardurilor, Hybrid Guard și metricile. Trebuie verificat dacă atacurile platform-level și memory-level pot fi reprezentate integral prin date și stări pregătite în avans. Structura repo-ului este propusă, nu validată încă față de implementarea originală.
