<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-pt-BR-dark.svg">
  <img src="assets/brand/banner-pt-BR-light.svg" alt="Contenção do raio de explosão: Num modelo ilustrativo de 1.200 hosts, com 16 segmentos caem 70,1% dos hosts em 9 épocas e 3,4% quando a propagação para após 3." width="900">
</picture>

[English](README.md) · **Português (Brasil)** · [Español](README.es.md) · [Italiano](README.it.md) · [עברית](README.he.md)

**Um modelo Monte Carlo reproduzível da propagação lateral de ransomware e de quanto a microssegmentação Zero Trust e uma janela de contenção mais curta alteram, cada uma, a proporção de hosts comprometidos, sob parâmetros assumidos.**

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
> **Achado.** Neste modelo ilustrativo, encurtar a janela de contenção de 9 para 3 épocas reduz a parcela média de hosts
> comprometidos mais do que dividir a rede em 16 segmentos: de 100,0% para **5,1%**, contra 100,0% para **70,1%**. A
> janela é um dado de entrada assumido, não medido, e o modelo não tem detector. Ele apenas interrompe a propagação
> após `D` épocas.

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-pt-BR-dark.svg">
  <img src="assets/brand/cards-pt-BR-light.svg" alt="Quatro células: 100,0% dos hosts comprometidos em rede plana com propagação por 9 épocas, 70,1% com 16 segmentos e 9 épocas, 5,1% em rede plana com interrupção após 3 épocas, 3,4% com 16 segmentos e 3 épocas" width="900">
</picture>
</p>

Este repositório **tem como motivação** os relatos públicos sobre o ataque de ransomware de 2024 à Change
Healthcare. Ele não representa essa rede, não usa nenhum dado dela e não estima o
impacto daquele incidente. Trata-se de um modelo estocástico **ilustrativo** em que todos os parâmetros
são suposições. É um modelo pequeno e determinístico, que se lê por inteiro. Os resultados são gerados de novo a partir
de uma semente fixa, e um manifesto lista os hashes do código-fonte e dos arquivos de resultado.

## Contribuições

1. **Um modelo transparente de propagação**: processo de contato suscetível-infectado por segmento, com
   vazamento de tráfego leste-oeste sob bloqueio por padrão (`blast_radius.py`, especificação em
   [`docs/algorithm.md`](docs/algorithm.md)).
2. **Resultados que separam os dois controles**: 400.000 réplicas para três cenários principais, uma
   grade de detecção que cruza segmentos e janelas de contenção e uma análise de sensibilidade que varia um fator por vez
   ([`docs/findings.md`](docs/findings.md)). A grade mostra que o efeito de cada controle
   depende do valor do outro.
3. **Uma verificação de reprodutibilidade ao alcance de qualquer pessoa**: um manifesto SHA-256 que vincula o código-fonte aos
   resultados numéricos ([`output/hash-chain.md`](output/hash-chain.md), veja *Integridade* abaixo).

## Visão geral do modelo

```mermaid
flowchart LR
    A["1 host infectado<br/>(acesso inicial assumido)"] --> B["cada host infectado<br/>faz tentativas laterais<br/>(intensidade deg por época)"]
    B --> C{"alvo no<br/>mesmo segmento?"}
    C -- "dentro do segmento" --> D["comprometimento com prob. p"]
    C -- "entre segmentos (bloqueio por padrão)" --> E["travessia permitida com prob. f<br/>depois comprometimento com prob. p"]
    D --> F["atualiza as contagens de infectados"]
    E --> F
    F -- "época &lt; D" --> B
    F -- "época = D (propagação interrompida)" --> G["raio de explosão = infectados / N"]
```

`N` = hosts, `S` = segmentos, `deg` = intensidade de contato lateral, `p` = probabilidade de comprometimento ao alcançar o alvo, `f` =
fração permitida do tráfego leste-oeste, `D` = épocas até a interrupção da propagação. Uma **época** é um
passo adimensional de propagação, não um dia do calendário. `deg` é uma intensidade, não um limite rígido.
Cada segmento sorteia seus comprometimentos de forma independente, de modo que um host infectado pode comprometer mais de
`deg` hosts em uma época (3,1% de 40.000 execuções de uma época ultrapassaram 6).

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-pt-BR-dark.svg">
  <img src="assets/brand/chart-pt-BR-light.svg" alt="16 segmentos: o raio de explosão médio por número de épocas até a contenção é de 1,2% em 2 épocas, 3,4% em 3, 6,5% em 4, 17,1% em 6, 70,1% em 9 e 99,1% em 12" width="900">
</picture>
</p>

## Início rápido

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/verify-dark.gif">
  <img src="assets/demo/verify-light.gif" alt="Gravação do terminal: os testes passam e os valores SHA-256 de blast_radius.py e run_all.py coincidem com os listados em output/hash-chain.md" width="900">
</picture>

**Google Colab (sem configuração):** abra o selo acima ou
[`colab/replication.ipynb`](colab/replication.ipynb). O notebook incorpora o modelo e executa novamente as quatro
células do achado com 400.000 réplicas e sementes de 513 a 516. Assim, as médias coincidem com as
registradas no repositório até cerca de um décimo de ponto, não byte a byte.

**Execução local (Python 3.11 ou superior, exigência da versão fixada do NumPy):**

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

## Protocolo de replicação em cinco passos

1. **Confira o código-fonte**: `shasum -a 256 blast_radius.py run_all.py` e compare com
   [`output/hash-chain.md`](output/hash-chain.md).
2. **Execute os testes**: `python -m pytest -q`.
3. **Execute o experimento**: `python run_all.py` (determinístico, semente 513).
4. **Gere novamente o manifesto**: `python make_provenance.py`.
5. **Compare**: `chain_hash` deve permanecer inalterado. Só a seção "Informational" (plataforma,
   versões das bibliotecas, commit, hashes das figuras) pode variar entre máquinas.

> [!WARNING]
> Se mudar um arquivo de código ou de números coberto pela cadeia, `chain_hash` muda. Uma divergência significa que pelo menos uma das entradas é diferente;
> compare os hashes individuais do manifesto para achar qual.

## Integridade

`make_provenance.py` calcula um único **`chain_hash`**, o SHA-256 de uma representação JSON canônica dos
parâmetros, dos hashes SHA-256 de quatro arquivos de código-fonte (`blast_radius.py`, `run_all.py`,
`make_provenance.py`, `tests/test_blast_radius.py`) e dos hashes SHA-256 de duas saídas numéricas
(`results.json`, `raw_replicas.jsonl`). É possível reproduzir os resultados numéricos bit a bit a partir da semente
com a versão fixada do NumPy, de modo que uma nova execução deve dar o mesmo hash; outro formato de
fim de linha mudaria os bytes. Trata-se de um **manifesto de conteúdo**, não de uma
prova de execução. Ele não abrange o README, os documentos, o notebook, o Dockerfile nem
os metadados. Os hashes das figuras, a plataforma e o commit são registrados, mas ficam fora do hash porque
variam entre máquinas. Não há âncora externa nem carimbo de tempo para o hash publicado.
Quem quiser uma referência independente deve guardar uma cópia do hash divulgado.

## Resultados

Quatro células da mesma grade de detecção (40.000 réplicas cada, semente-mestre 513):

| Raio de explosão médio | 9 épocas | 3 épocas |
|---|---|---|
| Rede plana | 100,0% | 5,1% |
| 16 segmentos | 70,1% | 3,4% |

As execuções com 400.000 réplicas de três dessas células dão 100,0%, 70,2% e 3,5%, com intervalos de confiança de 95%
cujas semiamplitudes são de 0,001, 0,043 e 0,004 ponto. Esses intervalos descrevem o erro de Monte Carlo
da média simulada, condicionado aos parâmetros. Nada dizem sobre a incerteza do modelo ou
dos parâmetros. A grade completa (2 a 12 épocas, 1 a 64 segmentos) está em
[`output/results.json`](output/results.json); [`docs/findings.md`](docs/findings.md) traz linhas selecionadas e as demais tabelas.

Leitura da grade: em uma rede plana, interromper a propagação após 2 épocas dá um valor final de 1,3%, abaixo dos 3,4% de 16
segmentos com interrupção após 3. Dividir em 16 segmentos reduz mais a média com 6 épocas,
de 85,6% para 17,1%. A queda é de cerca de 30 pontos com 9 épocas, de 1,7 com 3 e de menos de 1 com 12, quando quase todos os hosts já caíram.

> [!NOTE]
> Mais réplicas estreitam o intervalo em torno da média simulada; não aproximam o modelo de uma rede real. Para isso é
> preciso outro modelo ou parâmetros medidos. O [`ROADMAP.md`](ROADMAP.md) prevê um grafo explícito de hosts.

## O que se afirma e o que não se afirma

**Afirma-se.** Sob os parâmetros assumidos, neste modelo de campo médio, as médias são as das células acima,
a ordem (rede plana, 16 segmentos em 9 épocas, 16 segmentos em 3 épocas) se mantém em cada uma das
nove linhas da análise de sensibilidade que varia um fator por vez (seis perturbações e três cópias do cenário de referência) e os números publicados podem ser gerados novamente a partir da semente.

**Não se afirma.**

- Nada sobre uma rede ou um incidente real. Nenhum parâmetro foi calibrado com dados, e o modelo
  não inclui detector, atraso na resposta nem falha de isolamento. "3 épocas" é a suposição de que algo
  interrompe a propagação após 3 passos. Rótulos como detecção comportamental ou EDR descrevem a
  motivação, não um componente do modelo.
- Que os dois controles se reforcem mutuamente. Na grade, o que um acrescenta depende do valor do outro,
  e com janela de 3 épocas a segmentação acrescenta pouco.
- Que haja independência dos parâmetros. Só a ordem se mantém na análise de sensibilidade. Em 9 épocas, a
  média com 16 segmentos varia de 24,4% a 95,4% e, em 3 épocas, de 1,6% a 5,3%. Não se testaram
  perturbações conjuntas nem alterações na razão entre as janelas.
- Que `cross` e `f` sejam identificáveis separadamente. Só o produto dos dois entra na dinâmica.

**Limitações conhecidas que exigem uma nova versão** (o manifesto sela o código-fonte e os resultados, veja
[ADR 4](docs/adr/0004-readme-and-brand-assets-outside-the-manifest.md)):

- Segmentos de tamanhos desiguais (quando o número de segmentos não divide 1.200): a pressão entre segmentos divide pelo complemento do segmento de destino, enquanto uma escolha uniforme entre hosts fora do segmento de origem usaria o tamanho do segmento de origem; a diferença é de no máximo um host por segmento. O surto começa no segmento 0, um host maior quando há resto.
- `raw_replicas.jsonl` contém três registros agregados (resumo e histograma de 50 classes), não as
  réplicas brutas.
- Os oito testes de `tests/` verificam determinismo, limites e monotonicidade, não as médias publicadas.
  `assets/brand/` confere números selecionados do README em inglês e das imagens contra
  `output/results.json`, e que as cinco edições trazem o mesmo conjunto de números.
- As células do mapa de calor (1 segmento, 9 épocas) e (2 segmentos, 2 épocas) compartilham a semente 529.

## Estrutura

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

Os nomes dos arquivos das figuras em `output/` estão em português (`fig1_blast_distribuicao.png`, ...) e são mantidos
como estão. O manifesto registra os hashes das figuras como informação, fora do `chain_hash`.

## Documentação

- [`docs/algorithm.md`](docs/algorithm.md): especificação do modelo, pseudocódigo, parâmetros, limitações.
- [`docs/findings.md`](docs/findings.md): tabelas de resultados, sensibilidade, curva.
- [`output/hash-chain.md`](output/hash-chain.md): o manifesto.
- [`ROADMAP.md`](ROADMAP.md): v2.0 planejada (topologia explícita em grafo de hosts).

## Autoria

**Carlos Ulisses Flores** — Codex Hash Research Laboratory

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img src="assets/brand/lab-lockup-light.png" alt="Codex Hash Research Laboratory" height="44">
</picture>

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/web-ulissesflores.com-blue.svg)](https://ulissesflores.com) ·
[Página deste repositório](https://ulissesflores.com/repositorios/blast-radius-containment)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-green.svg)](http://lattes.cnpq.br/6905246706890561)

## Citação

> [!NOTE]
> O selo usa o **DOI do conceito** (`10.5281/zenodo.20769939`), que aponta para a versão arquivada mais recente. O **DOI da
> versão** abaixo (`10.5281/zenodo.20769940`) é a versão 1.0.0, arquivada antes da correção do tamanho dos segmentos; para
> citar os resultados corrigidos, informe também o commit. Metadados legíveis por máquina: [`CITATION.cff`](CITATION.cff).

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

## Licença

Código (`blast_radius.py`, `run_all.py`, `make_provenance.py`, `tests/`, `assets/brand/*.py`) sob
**Apache-2.0** ([`LICENSE`](LICENSE)). Documentação, figuras e resultados numéricos sob
**CC BY 4.0** ([`LICENSES/`](LICENSES)). Nenhuma das duas licenças abrange a marca do laboratório
([`NOTICE`](NOTICE)).

## Referências fundamentais

- Rose, S., Borchert, O., Mitchell, S. & Connelly, S. (2020). *Zero Trust Architecture* (NIST SP 800-207). https://doi.org/10.6028/NIST.SP.800-207
- Rais, R., Morillo, C., Gilman, E. & Barth, D. (2024). *Zero Trust Networks* (2nd ed.). O'Reilly.
- Anderson, R. J. (2020). *Security Engineering* (3rd ed.). Wiley.

Estas obras fundamentam a ideia arquitetural (bloqueio por padrão do tráfego leste-oeste, reutilização de credenciais). Nenhuma delas
dá respaldo a qualquer valor numérico do modelo.

## Nota de correção

**2026-12-22.** A versão 1.0.0 calculava o tamanho do segmento como `1200 // S`; 32 e 64 segmentos deixavam de fora 16 e 48 hosts. Com a correção, as médias em 9 épocas vão de 39,0% para 40,4% e de 15,6% para 17,6%. As células de 1 e 16 segmentos não mudam. A versão arquivada mantém o erro. Veja [`ERRATA.md`](ERRATA.md).
