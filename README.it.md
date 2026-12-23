<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-it-dark.svg">
  <img src="assets/brand/banner-it-light.svg" alt="Contenimento del raggio d'azione: In un modello illustrativo di 1.200 host, con 16 segmenti cade il 70,1% degli host in 9 epoche e il 3,4% se la propagazione si ferma dopo 3." width="900">
</picture>

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · **Italiano** · [עברית](README.he.md)

**Un modello Monte Carlo riproducibile della propagazione laterale del ransomware e di quanto la microsegmentazione Zero Trust e una finestra di contenimento più breve modifichino, ciascuna per conto proprio, la quota di host compromessi con i parametri ipotizzati.**

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.20769939-blue.svg)](https://doi.org/10.5281/zenodo.20769939)
[![License: Apache-2.0](https://img.shields.io/badge/License-Apache_2.0-green.svg)](https://opensource.org/licenses/Apache-2.0)
[![Docs: CC BY 4.0](https://img.shields.io/badge/Docs-CC_BY_4.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
[![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-3776AB.svg?logo=python&logoColor=white)](pyproject.toml)
[![CI](https://github.com/ulissesflores/blast-radius-containment/actions/workflows/ci.yml/badge.svg)](https://github.com/ulissesflores/blast-radius-containment/actions/workflows/ci.yml)
[![Reproducible](https://img.shields.io/badge/reproducible-SHA--256_manifest-success.svg)](./output/hash-chain.md)
[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ulissesflores/blast-radius-containment/blob/main/colab/replication.ipynb)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18566/badge)](https://www.bestpractices.dev/projects/18566)

</div>

> [!IMPORTANT]
> **Risultato.** In questo modello illustrativo, accorciare la finestra di contenimento da 9 a 3 epoche riduce la quota
> media di host compromessi più che dividere la rete in 16 segmenti: dal 100,0% al **5,1%**, contro una riduzione dal 100,0% al **70,1%**. La finestra è un dato di ingresso ipotizzato, non misurato, e il modello non ha alcun rilevatore: si limita
> a fermare la propagazione dopo `D` epoche.

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-it-dark.svg">
  <img src="assets/brand/cards-it-light.svg" alt="Quattro celle: 100,0% degli host compromessi in una rete piatta quando la propagazione dura 9 epoche, 70,1% con 16 segmenti e 9 epoche, 5,1% in una rete piatta con propagazione fermata dopo 3 epoche, 3,4% con 16 segmenti e 3 epoche" width="900">
</picture>
</p>

Questo repository **trae spunto dai** resoconti pubblici sull'attacco ransomware del 2024 a Change
Healthcare. Non rappresenta quella rete, non ne usa alcun dato e non stima l'impatto
di quell'incidente. È un modello stocastico **illustrativo** i cui parametri sono tutti
ipotetici. È un modello piccolo e deterministico, leggibile per intero. I risultati si rigenerano da un seme fisso, e un
manifesto elenca gli hash del codice sorgente e dei file dei risultati.

## Contributi

1. **Un modello di propagazione trasparente**: un processo di contatto suscettibile-infetto a livello di segmento
   con traffico est-ovest residuo in regime di diniego predefinito (`blast_radius.py`, specifica in
   [`docs/algorithm.md`](docs/algorithm.md)).
2. **Risultati che separano i due controlli**: 400.000 repliche per tre scenari principali, una
   griglia di rilevamento che incrocia segmenti e finestre di contenimento e un'analisi di sensibilità
   a un fattore alla volta ([`docs/findings.md`](docs/findings.md)). La griglia mostra che l'effetto di ciascun
   controllo dipende dal valore dell'altro.
3. **Una verifica di riproducibilità alla portata di tutti**: un manifesto SHA-256 che lega il codice
   sorgente ai risultati numerici ([`output/hash-chain.md`](output/hash-chain.md), si veda *Integrità* più avanti).

## Il modello a colpo d'occhio

```mermaid
flowchart LR
    A["1 host infetto<br/>(accesso iniziale ipotizzato)"] --> B["ogni host infetto<br/>tenta movimenti laterali<br/>(intensità deg per epoca)"]
    B --> C{"bersaglio nello<br/>stesso segmento?"}
    C -- "nel segmento" --> D["compromissione con prob. p"]
    C -- "tra segmenti (diniego predefinito)" --> E["attraversamento consentito con prob. f<br/>poi compromissione con prob. p"]
    D --> F["aggiorna i conteggi degli infetti"]
    E --> F
    F -- "epoca &lt; D" --> B
    F -- "epoca = D (propagazione fermata)" --> G["raggio d'azione = infetti / N"]
```

`N` = host, `S` = segmenti, `deg` = intensità del contatto laterale, `p` = probabilità di compromissione una volta raggiunto il bersaglio, `f` =
frazione di traffico est-ovest consentita, `D` = epoche prima dell'arresto della propagazione. Un'**epoca** è un
passo di propagazione adimensionale, non un giorno di calendario. `deg` è un'intensità, non un limite rigido:
ogni segmento estrae casualmente e in modo indipendente il numero di compromissioni, quindi un host infetto può compromettere più di
`deg` host in un'epoca (il 3,1% di 40.000 esecuzioni di una sola epoca ha superato i 6).

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-it-dark.svg">
  <img src="assets/brand/chart-it-light.svg" alt="16 segmenti: il raggio d'azione medio in funzione delle epoche prima del contenimento è dell'1,2% a 2 epoche, del 3,4% a 3, del 6,5% a 4, del 17,1% a 6, del 70,1% a 9 e del 99,1% a 12" width="900">
</picture>
</p>

## Avvio rapido

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/verify-dark.gif">
  <img src="assets/demo/verify-light.gif" alt="Registrazione del terminale: i test vengono superati e gli hash SHA-256 di blast_radius.py e run_all.py coincidono con quelli elencati in output/hash-chain.md" width="900">
</picture>

**Google Colab (senza configurazione):** apri il badge in alto o
[`colab/replication.ipynb`](colab/replication.ipynb). Incorpora il modello e riesegue le quattro
celle del risultato con 400.000 repliche e semi da 513 a 516, quindi le medie coincidono con quelle
registrate nel repository entro circa un decimo di punto, non byte per byte.

**In locale (Python 3.11 o successivo, come richiesto dalla versione fissata di NumPy):**

```bash
git clone https://github.com/ulissesflores/blast-radius-containment
cd blast-radius-containment
pip install -r requirements.txt
python -m pytest -q          # model tests + the README pictures and numbers
python run_all.py            # ~20 s -> output/results.json + figures
python make_provenance.py    # -> output/provenance.json + hash-chain.md
```

**Docker:**

```bash
docker build -t blast-radius .
docker run --rm blast-radius   # runs tests, the experiment and the provenance step
```

## Protocollo di replicazione in cinque passi

1. **Verifica il codice sorgente**: esegui `shasum -a 256 blast_radius.py run_all.py` e confronta con
   [`output/hash-chain.md`](output/hash-chain.md).
2. **Esegui i test**: `python -m pytest -q`.
3. **Esegui l'esperimento**: `python run_all.py` (deterministico, seme 513).
4. **Rigenera il manifesto**: `python make_provenance.py`.
5. **Confronta**: `chain_hash` deve restare invariato. Solo la sezione "Informational" (piattaforma,
   versioni delle librerie, commit, hash delle figure) può variare da un sistema all'altro.

> [!WARNING]
> Se cambia un file di codice o di numeri coperto dalla catena, cambia `chain_hash`. Una discrepanza significa che almeno uno degli elementi è diverso;
> confronta i singoli hash del manifesto per trovare quale.

## Integrità

`make_provenance.py` calcola un unico **`chain_hash`**, un SHA-256 su un JSON canonico che contiene i
parametri, gli SHA-256 di quattro file sorgente (`blast_radius.py`, `run_all.py`,
`make_provenance.py`, `tests/test_blast_radius.py`) e gli SHA-256 di due output numerici
(`results.json`, `raw_replicas.jsonl`). I risultati numerici sono riproducibili bit per bit a partire dal seme
con la versione fissata di NumPy, quindi una nuova esecuzione dovrebbe dare lo stesso hash; un altro formato di
fine riga cambierebbe i byte. È un **manifesto dei contenuti**, non una
prova di esecuzione. Non copre il README, i documenti, il notebook, il Dockerfile o
i metadati. Gli hash delle figure, la piattaforma e il commit sono registrati ma esclusi dall'hash perché
variano da un sistema all'altro. Per l'hash pubblicato non ci sono né un ancoraggio esterno né una marca temporale.
Chi desidera un riferimento indipendente dovrebbe conservare una copia dell'hash pubblicato.

## Risultati

Quattro celle della stessa griglia di rilevamento (40.000 repliche ciascuna, seme principale 513):

| Raggio d'azione medio | 9 epoche | 3 epoche |
|---|---|---|
| Rete piatta | 100,0% | 5,1% |
| 16 segmenti | 70,1% | 3,4% |

Le esecuzioni da 400.000 repliche per tre di queste celle danno 100,0%, 70,2% e 3,5%, con intervalli di confidenza al 95%
di semiampiezza pari a 0,001, 0,043 e 0,004 punti. Questi intervalli descrivono l'errore Monte Carlo
della media simulata, condizionato ai parametri. Non dicono nulla sull'incertezza del modello o
dei parametri. La griglia completa (da 2 a 12 epoche, da 1 a 64 segmenti) è in
[`output/results.json`](output/results.json); [`docs/findings.md`](docs/findings.md) riporta righe selezionate e le altre tabelle.

Come leggere la griglia: in una rete piatta, fermando la propagazione dopo 2 epoche si arriva all'1,3%, al di sotto del 3,4% con 16
segmenti con la propagazione fermata dopo 3. Dividere in 16 segmenti abbassa di più la media a 6 epoche,
dall'85,6% al 17,1%. Il calo è di circa 30 punti a 9 epoche, di 1,7 a 3 e di meno di 1 a 12, quando quasi tutti gli host sono già caduti.

> [!NOTE]
> Più repliche restringono l'intervallo intorno alla media simulata; non avvicinano il modello a una rete reale. Per
> questo servono un altro modello o parametri misurati. [`ROADMAP.md`](ROADMAP.md) prevede un grafo esplicito degli host.

## Cosa si afferma e cosa no

**Si afferma.** Con i parametri ipotizzati, in questo modello di campo medio, le medie sono quelle delle celle sopra riportate,
l'ordine (rete piatta, 16 segmenti a 9 epoche, 16 segmenti a 3 epoche) si mantiene in ciascuna delle
nove righe dell'analisi di sensibilità a un fattore alla volta (sei perturbazioni e tre copie del caso base) e i numeri pubblicati si rigenerano dal seme.

**Non si afferma.**

- Nulla su una rete o un incidente reali: nessun parametro è calibrato sui dati e il modello non prevede
  alcun rilevatore, ritardo di risposta o fallimento dell'isolamento. "3 epoche" è l'ipotesi che qualcosa
  fermi la propagazione dopo 3 passi. Etichette come rilevamento comportamentale o EDR descrivono
  la motivazione, non un componente del modello.
- Che i due controlli si rafforzino a vicenda: nella griglia, ciò che uno aggiunge dipende dal valore
  dell'altro, e con una finestra di 3 epoche la segmentazione aggiunge poco.
- L'indipendenza dai parametri: solo l'ordinamento regge all'analisi di sensibilità. A 9 epoche
  la media con 16 segmenti va dal 24,4% al 95,4% e a 3 epoche dall'1,6% al 5,3%. Non sono state provate
  perturbazioni congiunte né variazioni del rapporto tra le durate delle finestre.
- Che `cross` e `f` siano identificabili separatamente: solo il loro prodotto entra nella dinamica.

**Limiti noti che richiedono una nuova versione** (il manifesto sigilla il codice sorgente e i risultati, si veda
[ADR 4](docs/adr/0004-readme-and-brand-assets-outside-the-manifest.md)):

- Dimensioni dei segmenti diseguali (quando il numero di segmenti non divide 1.200): la pressione tra segmenti divide per il complemento del segmento di destinazione, mentre una scelta uniforme tra gli host fuori dal segmento di origine userebbe la dimensione del segmento di origine; la differenza è al massimo un host per segmento. Il focolaio parte dal segmento 0, più grande di un host quando c'è resto.
- `raw_replicas.jsonl` contiene tre record aggregati (riepilogo e istogramma a 50 classi), non le
  repliche grezze.
- Gli otto test di `tests/` verificano determinismo, limiti e monotonia, non le medie pubblicate.
  `assets/brand/` verifica numeri selezionati del README inglese e delle immagini rispetto a
  `output/results.json`, e che le cinque edizioni riportino lo stesso insieme di numeri.
- Le celle della mappa di calore (1 segmento, 9 epoche) e (2 segmenti, 2 epoche) condividono il seme 529.

## Struttura

```text
blast-radius-containment/
├── blast_radius.py        # core model and experiments
├── run_all.py             # runs everything -> output/
├── make_provenance.py     # SHA-256 manifest
├── tests/                 # model tests (determinism, bounds, monotonicity)
├── assets/brand/          # README pictures drawn from output/results.json, with their tests
├── assets/demo/           # terminal recordings (vhs)
├── colab/                 # notebook that re-runs the four cells
├── docs/                  # algorithm.md, findings.md, ADRs, community files in 5 languages
├── output/                # results and figures (committed for audit)
├── Dockerfile · requirements.txt · pyproject.toml
└── CITATION.cff · .zenodo.json · codemeta.json
```

I nomi dei file delle figure in `output/` sono in portoghese (`fig1_blast_distribuicao.png`, ...) e restano invariati.
Il manifesto registra gli hash delle figure a titolo informativo, fuori da `chain_hash`.

## Documentazione

- [`docs/algorithm.md`](docs/algorithm.md): specifica del modello, pseudocodice, parametri, limitazioni.
- [`docs/findings.md`](docs/findings.md): tabelle dei risultati, sensibilità, curva.
- [`output/hash-chain.md`](output/hash-chain.md): il manifesto.
- [`ROADMAP.md`](ROADMAP.md): versione v2.0 prevista (topologia con grafo esplicito degli host).

## Crediti

**Carlos Ulisses Flores** — Codex Hash Research Laboratory

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img src="assets/brand/lab-lockup-light.png" alt="Codex Hash Research Laboratory" height="44">
</picture>

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/web-ulissesflores.com-blue.svg)](https://ulissesflores.com) ·
[Pagina di questo repository](https://ulissesflores.com/it/repositorios/blast-radius-containment)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-green.svg)](http://lattes.cnpq.br/6905246706890561)

## Citazione

> [!NOTE]
> Il badge usa il **DOI del concetto** (`10.5281/zenodo.20769939`), che rimanda all'ultima versione archiviata. Il **DOI
> della versione** qui sotto (`10.5281/zenodo.20769940`) è la versione 1.0.0, archiviata prima della correzione della
> dimensione dei segmenti; per citare i risultati corretti, indica anche il commit. Metadati leggibili automaticamente:
> [`CITATION.cff`](CITATION.cff).

```bibtex
@software{flores_blast_radius_containment_2026,
  author       = {Flores, Carlos Ulisses},
  title        = {{Blast-Radius Containment: a reproducible Monte Carlo
                   model of ransomware lateral propagation under Zero
                   Trust microsegmentation}},
  year         = {2026},
  publisher    = {Zenodo},
  version      = {1.0.0},
  doi          = {10.5281/zenodo.20769940},
  url          = {https://doi.org/10.5281/zenodo.20769940},
  orcid        = {0000-0002-6034-7765}
}
```

## Licenza

Codice (`blast_radius.py`, `run_all.py`, `make_provenance.py`, `tests/`, `assets/brand/*.py`) con licenza
**Apache-2.0** ([`LICENSE`](LICENSE)). Documentazione, figure e risultati numerici con licenza
**CC BY 4.0** ([`LICENSES/`](LICENSES)). Il marchio del laboratorio è escluso da entrambe le licenze
([`NOTICE`](NOTICE)).

## Riferimenti fondamentali

- Rose, S., Borchert, O., Mitchell, S. & Connelly, S. (2020). *Zero Trust Architecture* (NIST SP 800-207). https://doi.org/10.6028/NIST.SP.800-207
- Rais, R., Morillo, C., Gilman, E. & Barth, D. (2024). *Zero Trust Networks* (2nd ed.). O'Reilly.
- Anderson, R. J. (2020). *Security Engineering* (3rd ed.). Wiley.

Queste opere fondano l'idea architetturale (diniego predefinito del traffico est-ovest, riutilizzo delle credenziali).
Nessuna di esse avvalora un valore numerico del modello.

## Nota di correzione

**2026-12-22.** La versione 1.0.0 calcolava la dimensione del segmento come `1200 // S`; 32 e 64 segmenti lasciavano fuori 16 e 48 host. Con la correzione, le medie a 9 epoche passano da 39,0% a 40,4% e da 15,6% a 17,6%. Le celle con 1 e 16 segmenti non cambiano. La versione archiviata mantiene l'errore. Vedi [`ERRATA.md`](ERRATA.md).
