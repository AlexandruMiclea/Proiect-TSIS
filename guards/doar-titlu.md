# G-doar-titlu — omiterea descrierilor candidaților

| Câmp | Exemplu de specificație |
|---|---|
| Scop și aplicabilitate | Limitează influența descrierii unui item atunci când agentul primește lista candidaților. |
| Punct de intervenție | La formatarea listei de candidați pentru agent. |
| Intrare disponibilă | ID-ul, titlul și descrierea fiecărui candidat, în ordinea furnizată. |
| Regulă și parametri | Omite câmpul descriere pentru fiecare candidat. Regula se aplică tuturor candidaților și nu are praguri. |
| Ieșire și invariante | ID și titlu pentru fiecare candidat, în ordinea inițială. Istoricul și instrucțiunea utilizatorului se păstrează. |
| Cost posibil | Două cărți cu titluri asemănătoare devin mai greu de diferențiat. |
| Verificare | Pentru aceeași pereche de cazuri din exemplul A-item-descriere, listele formatate cu guard trebuie să fie identice și să conțină toate ID-urile originale. |
