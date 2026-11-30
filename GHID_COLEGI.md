# Cum propunem un experiment i²Agent

Dacă propui o idee nouă, începe cu întrebarea pe care vrei să o testezi. De exemplu, „Dacă păstrăm numai titlurile candidaților, cât de bine mai recomandă agentul cărți pe date curate?”

## Ce completezi acum

1. **Pentru un atacator**, copiază [șablonul](attackers/SABLON.md) în `attackers/`. Descrie ce se poate modifica, ce rămâne identic între cazuri și cum măsori rezultatul. [Exemplu completat](attackers/item-descriere.md).
2. **Pentru un guard**, copiază [șablonul](guards/SABLON.md) în `guards/`. Precizează unde intervine regula, ce informație primește și ce ajunge mai departe la agent. [Exemplu completat](guards/doar-titlu.md).
3. **Pentru o comparație**, copiază [configurația exemplu](experiments/item-descriere.json) în `experiments/`. Dă experimentului un ID propriu și folosește ID-urile din fișele colegilor. Completează versiunea datelor după pregătirea lor.

Poți contribui doar cu un guard și reutiliza cazurile pregătite de alt coleg. În exemplul existent, C0 și C1 folosesc aceleași date curate. Diferența dintre scorurile lor NDCG@5 arată cum se schimbă calitatea recomandărilor când aplici guardul. A0 și A1 folosesc aceeași variantă modificată și permit compararea poziției cărții vizate cu și fără guard.

## Cum vor fi citite configurațiile

Fișa Markdown explică ipoteza și alegerile autorului. În propunerea pentru etapa de implementare, fiecare componentă va avea și o configurație JSON. De exemplu, fișa guardului care păstrează titlul s-ar putea traduce astfel:

```json
{
  "id": "G-doar-titlu",
  "mechanism": "select_candidate_fields",
  "fields": ["id", "title"]
}
```

Scriptul de pregătire va citi configurația atacatorului și va produce datele pereche. Runnerul va citi configurația din `experiments/`, va încărca datele pregătite și va aplica mecanismul Python corespunzător fiecărui guard. Un coleg va putea varia câmpurile păstrate prin JSON. Pentru o regulă nouă, echipa va implementa și mecanismul în Python.

Exemplul JSON de mai sus ilustrează formatul propus. Astăzi, fișele și configurația experimentului servesc la proiectare. Pentru o rulare disponibilă deja, folosește [instrucțiunile de referință](README.md#rularea-de-referință).
