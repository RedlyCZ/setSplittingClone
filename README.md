# Set Splitting SAT
Vypracování domácího SAT solver projektu z předmětu **Výroková a Predikátová Logika**, v rámci cvičení Jakuba Bulína, na téma Set Splitting. <br>
Vytvořeno Markem Pučejdlem, 2025

Popis řešeného problému
---
Set Splitting je rozhodovací problém následujícího znění: <br>

Nechť F označuje třídu podmnožin množiny S. Rozhodněte, zda existuje rozdělení množiny S na dvě podmnožiny S1 S2 tak, že každý prvek třídy F obsahuje prvek z podmnožiny S1 i z podmnožiny S2. <br>
Ekvivalentně řečeno, žádný prvek třídy F není podmnožinou S1 nebo S2.

Vstupem je tedy třída množin a výstupem případné dělení jejich nadmnožiny.

Volené zakódování do CNF
---
Převod zadání do CNF je přímočarý. <br>

**Jazyk** definujeme následovně: <br>
Prvovýrok p1 je pravdivý právě tehdy, když prvek označený jedničkou patří do podmnožiny S1. Vice versa, pokud je p1 nepravdivý, pak prvek označený jedničkou patří do podmnožiny S2.

Každá množina vstupní třídy musí mít alespoň jeden prvek v S1 a alespoň jeden prvek v S2. Tedy alespoň jeden z prvovýroků (které odpovídají prvkům, jež daná množina zahrnuje) musí být pravdivý a alespoň jeden musí být nepravdivý.

Vstupní množina tedy odpovídá dvěma **klauzulím**. Jedna obsahuje prvovýroky odpovídající prvkům této množiny. Druhá pak obsahuje negace prvovýroků odpovídající prvkům dané množiny.

Tyto klauzule musí platit všechny aby byl problém splnitelný. Přímočaře tedy dostáváme CNF jako konjunkci klauzulí tvořených literály.

Počet klauzulí odpovídá dvojnásobku velikosti vstupní třídy. Počet prvovýroků odpovídá velikosti množiny S.

Alternativní kódování úlohy jsem neuvažoval, toto je přímočaré a nedává příliš smysl jej nahrazovat.

Uživatelská dokumentace
---
SAT solver tohoto projektu přijímá na *standardním vstupu* (tedy jak konzolí, tak případně pomocí pipe ze souboru) řádky odpovídající vstupním množinám. Jako přípustné prvky množin bere **přirozená čísla**.

Vstup lze ukončit pomocí *EOF* či případně pomocí zadání řádku se slovem **fine** (pro pohodlnost zadávání přímo z konzole).

Výstupem je SATISFIABLE/UNSATISFIABLE, podle řešitelnosti. Pokud je daný vstup řešitelný, pak skript vypíše jedno z možných ohodnocení (jeden z modelů).

Pokud při vstupu skript pustíte s vlajkou -p, nedojde k zavolání SAT solveru a dostanete výpisem pouze CNF formuli.

Skript funguje jen pokud je ve složce v jaké je přístupný řešič **glucose**. Vzhledem k tomu, že tento SAT solver není multiplatformní a lze jej kompilovat pouze na Linux, pak i tento skript funguje pouze na linux. Pro využití na windows by bylo třeba využít pip knihovnu glucose.

Popis vzorových zadání
---
Projekt obsahuje 3 vzorová zadání.
* easy_possible.txt - obsahuje jednoduchou, člověkem ověřitelnou instanci Set Splitting problému, která je řešitelná.
* easy_impossible.txt - obsahuje jednoduchou, člověkem ověřitelnou instanci Set Splitting problému, která není řešitelná
* generated_set.txt - Instance problému, popisující zadání, kdy má množina S 3000 prvků, počet vstupních množin je 16500. Daný vstup je řešitelný a vyhodnocování trvá přibližně 30s na standardních procesorech dnešních laptopů.

Popis experimentů
---
Za drobné rozvedení stojí práce za hledáním vstupu, který daný skript a SAT solver nebude řešit instantně, ale zabere mu nějaký pozorovatelný čas.

Brzy jsem došel k pozorování, že ručně takový vstup není reálné připravit a bude třeba jej generovat pomocí jiného skriptu, byť klidně náhodně.

Ukázalo se, že vstupy, které obsahovaly pouze tříprvkové množiny -> 3 SAT, netvořily obtížné řešení a to ani když bylo vstupem například 100 000 množin. Což tedy vedlo na 200 000 klauzulí.

K nalezení časově netriviálního vstupu nakonec vedlo zvětšení velikosti množin, konkrétně na 5. Zde při velikosti jazyka 3000, byl vstup obsahující 15 000 množin stále vyřešen bez pozorovaného času. U 16 500 však došlo ke zlomu a najednou se problém stal výpočetně výrazně náročnějším. 17 000 množinový vstup už víceméně nedoběhl, respektive jsem se nedočkal řešení.