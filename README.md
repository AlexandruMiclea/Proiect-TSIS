# Proiect TSIS — evaluarea i²Agent

Proiectul urmărește efectul mecanismelor de apărare asupra recomandărilor i²Agent. [Planul experimental](paper/EXPERIMENTAL_FRAMEWORK.md) descrie comparațiile propuse și deciziile încă deschise.

| Director | Rol |
|---|---|
| i2agent/ | Implementarea de bază și documentația iAgent |
| datasets/ | Date originale, curate și atacate, plus utilitarul de inspecție |
| attackers/ | Modelele de atacator prevăzute în plan |
| guards/ | Mecanismele de apărare propuse |
| experiments/ | Configurațiile experimentelor |
| evaluation/ | Evaluarea comparativă |
| results/ | Rezultate locale și loguri |
| reports/ | Rapoarte comparative |
| paper/ | Planul experimental și lucrarea |

## Rularea de referință

Din rădăcina proiectului, instalează dependențele cu `pip install -r requirements.txt`. Descarcă fișierele InstructRec în `datasets/original/` și configurează `OPENAI_API_KEY` în mediu. [Documentația iAgent](i2agent/README.md) include sursa datelor și combinațiile de dataset și domeniu.

```bash
python run.py --dataset amazon --domain books --agent_type dynamic
```

Această comandă rulează i²Agent cu memorie dinamică și scrie în `results/amazon_books/`. Pentru varianta statică folosește `--agent_type static`. Guardul se alege cu `--guard` (implicit `G0`, fără apărare). Este implementat [G1, întărirea promptului](guards/G1-intarire-prompt.md). Configurațiile experimentale sunt încă în etapa de proiectare.

## Cum propui un atacator sau un guard

Copiază [șablonul pentru atacator](attackers/SABLON.md) sau [șablonul pentru guard](guards/SABLON.md) în același director, sub un nume descriptiv. Alege un ID și folosește-l și în configurația experimentului. Pentru primul exemplu, citește împreună [fișa atacatorului la nivel de item](attackers/item-descriere.md), [fișa guardului care păstrează doar titlul](guards/doar-titlu.md) și [configurația celor patru condiții](experiments/item-descriere.json).

În exemplu, G0 înseamnă rulare fără apărare. Compară poziția aceleiași cărți între C0 și A0, apoi între C1 și A1. Dacă promovarea este mai mică în a doua pereche, guardul a redus efectul observat. Compară separat NDCG@5 între C0 și C1 pentru a estima costul pe recomandările curate. Raportează numărul de clasamente invalide sau cu ținta absentă separat de diferențele de poziție.

JSON-ul descrie un experiment propus. Pentru reproducere, echipa trebuie să fixeze versiunea datelor, modelul și parametrii de generare, să pornească fiecare condiție cu aceeași memorie inițială și să păstreze aceleași selecții aleatoare. Runnerul curent acceptă argumentele de linie de comandă din exemplul de mai sus. Integrarea configurației JSON și a guardului este o etapă ulterioară.

Pentru prima contribuție, urmărește [ghidul pentru colegi](GHID_COLEGI.md), de la fișa Markdown până la configurația experimentului.
