## BM25 нашёл rationale в top-3, Dense — нет

**Claim 1274 / gold=SUPPORT:** The tip of the inner tube of the toxic type VI secretion system (T6SS) antibacterial effector in Escherichia coli (E. coli) carries toxic effector proteins.



### Полные исходные top-20 lists
**Dense**
1. doc_id=27731651 score=0.84507972
2. doc_id=22632303 score=0.84181291
3. doc_id=7145763 score=0.80566192
4. doc_id=4406819 score=0.80281043
5. doc_id=7481159 score=0.78797394
6. doc_id=12428814 score=0.77249277
7. doc_id=23440856 score=0.77089995
8. doc_id=22159299 score=0.71668649
9. doc_id=38805486 score=0.71378660
10. doc_id=31844040 score=0.71283352
11. doc_id=22561064 score=0.70812505
12. doc_id=41165286 score=0.70634663
13. doc_id=26625002 score=0.70417887
14. doc_id=24706198 score=0.69966573
15. doc_id=11837657 score=0.69877160
16. doc_id=23423230 score=0.69847810
17. doc_id=20132778 score=0.69589257
18. doc_id=1320137 score=0.69491893
19. doc_id=6836086 score=0.69488060
20. doc_id=35612665 score=0.69434285
**BM25**
1. doc_id=7481159 score=55.95780853
2. doc_id=4406819 score=52.85042038
3. doc_id=7145763 score=47.61912676
4. doc_id=27731651 score=46.61993748
5. doc_id=22632303 score=45.38214077
6. doc_id=12428814 score=43.89227430
7. doc_id=23440856 score=29.28922810
8. doc_id=7643848 score=24.81783033
9. doc_id=26625002 score=24.13622589
10. doc_id=17208742 score=23.82691859
11. doc_id=6836086 score=22.03531292
12. doc_id=24706198 score=21.65269717
13. doc_id=19661996 score=21.54399057
14. doc_id=22561064 score=20.27383304
15. doc_id=25519138 score=19.73581269
16. doc_id=471735 score=18.64718224
17. doc_id=21602220 score=18.47399170
18. doc_id=1320137 score=18.41623917
19. doc_id=5223817 score=18.11127315
20. doc_id=3893473 score=17.85980890
**RRF с вкладами обоих методов**
1. doc_id=27731651 RRF=0.03201844 (Dense rank=1, +0.01639344; BM25 rank=4, +0.01562500)
2. doc_id=7481159 RRF=0.03177806 (Dense rank=5, +0.01538462; BM25 rank=1, +0.01639344)
3. doc_id=4406819 RRF=0.03175403 (Dense rank=4, +0.01562500; BM25 rank=2, +0.01612903)
4. doc_id=7145763 RRF=0.03174603 (Dense rank=3, +0.01587302; BM25 rank=3, +0.01587302)
5. doc_id=22632303 RRF=0.03151365 (Dense rank=2, +0.01612903; BM25 rank=5, +0.01538462)
6. doc_id=12428814 RRF=0.03030303 (Dense rank=6, +0.01515152; BM25 rank=6, +0.01515152)
7. doc_id=23440856 RRF=0.02985075 (Dense rank=7, +0.01492537; BM25 rank=7, +0.01492537)
8. doc_id=26625002 RRF=0.02819138 (Dense rank=13, +0.01369863; BM25 rank=9, +0.01449275)
9. doc_id=22561064 RRF=0.02759802 (Dense rank=11, +0.01408451; BM25 rank=14, +0.01351351)
10. doc_id=24706198 RRF=0.02740240 (Dense rank=14, +0.01351351; BM25 rank=12, +0.01388889)
11. doc_id=6836086 RRF=0.02674273 (Dense rank=19, +0.01265823; BM25 rank=11, +0.01408451)
12. doc_id=1320137 RRF=0.02564103 (Dense rank=18, +0.01282051; BM25 rank=18, +0.01282051)
13. doc_id=7643848 RRF=0.01470588 (Dense rank=None, +0.00000000; BM25 rank=8, +0.01470588)
14. doc_id=22159299 RRF=0.01470588 (Dense rank=8, +0.01470588; BM25 rank=None, +0.00000000)
15. doc_id=38805486 RRF=0.01449275 (Dense rank=9, +0.01449275; BM25 rank=None, +0.00000000)
16. doc_id=17208742 RRF=0.01428571 (Dense rank=None, +0.00000000; BM25 rank=10, +0.01428571)
17. doc_id=31844040 RRF=0.01428571 (Dense rank=10, +0.01428571; BM25 rank=None, +0.00000000)
18. doc_id=41165286 RRF=0.01388889 (Dense rank=12, +0.01388889; BM25 rank=None, +0.00000000)
19. doc_id=19661996 RRF=0.01369863 (Dense rank=None, +0.00000000; BM25 rank=13, +0.01369863)
20. doc_id=11837657 RRF=0.01333333 (Dense rank=15, +0.01333333; BM25 rank=None, +0.00000000)
**RRF + cross-encoder**
1. doc_id=4406819 CE=5.369198; RRF=0.03175403 (Dense rank=4; BM25 rank=2)
2. doc_id=27731651 CE=4.482076; RRF=0.03201844 (Dense rank=1; BM25 rank=4)
3. doc_id=7481159 CE=4.086028; RRF=0.03177806 (Dense rank=5; BM25 rank=1)
4. doc_id=22632303 CE=3.778522; RRF=0.03151365 (Dense rank=2; BM25 rank=5)
5. doc_id=23440856 CE=3.615855; RRF=0.02985075 (Dense rank=7; BM25 rank=7)
6. doc_id=12428814 CE=3.196831; RRF=0.03030303 (Dense rank=6; BM25 rank=6)
7. doc_id=7145763 CE=3.059157; RRF=0.03174603 (Dense rank=3; BM25 rank=3)
8. doc_id=26625002 CE=-2.193948; RRF=0.02819138 (Dense rank=13; BM25 rank=9)
9. doc_id=31844040 CE=-3.805907; RRF=0.01428571 (Dense rank=10; BM25 rank=None)
10. doc_id=7643848 CE=-3.829602; RRF=0.01470588 (Dense rank=None; BM25 rank=8)
11. doc_id=6836086 CE=-3.872444; RRF=0.02674273 (Dense rank=19; BM25 rank=11)
12. doc_id=1320137 CE=-4.973841; RRF=0.02564103 (Dense rank=18; BM25 rank=18)
13. doc_id=22561064 CE=-5.068525; RRF=0.02759802 (Dense rank=11; BM25 rank=14)
14. doc_id=22159299 CE=-5.246139; RRF=0.01470588 (Dense rank=8; BM25 rank=None)
15. doc_id=17208742 CE=-5.576584; RRF=0.01428571 (Dense rank=None; BM25 rank=10)
16. doc_id=41165286 CE=-5.607855; RRF=0.01388889 (Dense rank=12; BM25 rank=None)
17. doc_id=11837657 CE=-6.021677; RRF=0.01333333 (Dense rank=15; BM25 rank=None)
18. doc_id=24706198 CE=-6.571311; RRF=0.02740240 (Dense rank=14; BM25 rank=12)
19. doc_id=38805486 CE=-6.967115; RRF=0.01449275 (Dense rank=9; BM25 rank=None)
20. doc_id=19661996 CE=-7.692635; RRF=0.01369863 (Dense rank=None; BM25 rank=13)
### Эталонное обоснование (doc_id и sentence IDs из разметки)
DOC 4406819 / SUPPORT: sentence IDs [4, 5]
DOC 4406819 / SUPPORT: sentence IDs [7]
### Переданные предложения (top-3 после сборки бюджета 2048)
**Dense**
```text
DOC 27731651 — A view to a kill: the bacterial type VI secretion system.
[0] The bacterial type VI secretion system (T6SS) is an organelle that is structurally and mechanistically analogous to an intracellular membrane-attached contractile phage tail.
[1] Recent studies determined that a rapid conformational change in the structure of a sheath protein complex propels T6SS spike and tube components along with antibacterial and antieukaryotic effectors out of predatory T6SS(+) cells and into prey cells.
[2] The contracted organelle is then recycled in an ATP-dependent process.
[3] T6SS is regulated at transcriptional and posttranslational levels, the latter involving detection of membrane perturbation in some species.
[4] In addition to directly targeting eukaryotic cells, the T6SS can also target other bacteria coinfecting a mammalian host, highlighting the importance of the T6SS not only for bacterial survival in environmental ecosystems, but also in the context of infection and disease.
[5] This review highlights these and other advances in our understanding of the structure, mechanical function, assembly, and regulation of the T6SS.
DOC 22632303 — Identification of T6SS-dependent effector and immunity proteins by Tn-seq in Vibrio cholerae.
[0] Type VI protein secretion system (T6SS) is important for bacterial competition through contact-dependent killing of competitors.
[1] T6SS delivers effectors to neighboring cells and corresponding antagonistic proteins confer immunity against effectors that are delivered by sister cells.
[2] Although T6SS has been found in more than 100 gram-negative bacteria including many important human pathogens, few T6SS-dependent effector and immunity proteins have been experimentally determined.
[3] Here we report a high-throughput approach using transposon mutagenesis and deep sequencing (Tn-seq) to identify T6SS immunity proteins in Vibrio cholerae.
[4] Saturating transposon mutagenesis was performed in wild type and a T6SS null mutant.
[5] Genes encoding immunity proteins were predicted to be essential in the wild type but dispensable in the T6SS mutant.
[6] By comparing the relative abundance of each transposon mutant in the mutant library using deep sequencing, we identified three immunity proteins that render protection against killing by T6SS predatory cells.
[7] We also identified their three cognate T6SS-secreted effectors and show these are important for not only antibacterial and antieukaryotic activities but also assembly of T6SS apparatus.
[8] The lipase and muramidase T6SS effectors identified in this study underscore the diversity of T6SS-secreted substrates and the distinctly different mechanisms that target these for secretion by the dynamic T6SS organelle.
DOC 7145763 — Tit-for-Tat: Type VI Secretion System Counterattack during Bacterial Cell-Cell Interactions
[0] The bacterial type VI secretion system (T6SS) is a dynamic organelle that bacteria use to target prey cells for inhibition via translocation of effector proteins.
[1] Time-lapse fluorescence microscopy has documented striking dynamics of opposed T6SS organelles in adjacent sister cells of Pseudomonas aeruginosa.
[2] Such cell-cell interactions have been termed "T6SS dueling" and likely reflect a biological process that is driven by T6SS antibacterial attack.
[3] Here, we show that T6SS dueling behavior strongly influences the ability of P. aeruginosa to prey upon heterologous bacterial species.
[4] We show that, in the case of P. aeruginosa, T6SS-dependent killing of either Vibrio cholerae or Acinetobacter baylyi is greatly stimulated by T6SS activity occurring in those prey species.
[5] Our data suggest that, in P. aeruginosa, T6SS organelle assembly and lethal counterattack are regulated by a signal that corresponds to the point of attack of the T6SS apparatus elaborated by a second aggressive T6SS(+) bacterial cell.
[6] PAPERFLICK:
```
**BM25**
```text
DOC 7481159 — Biochemical analysis of TssK, a core component of the bacterial Type VI secretion system, reveals distinct oligomeric states of TssK and identifies a TssK–TssFG subcomplex
[0] Gram-negative bacteria use the Type VI secretion system (T6SS) to inject toxic proteins into rival bacteria or eukaryotic cells.
[1] However, the mechanism of the T6SS is incompletely understood.
[2] In the present study, we investigated a conserved component of the T6SS, TssK, using the antibacterial T6SS of Serratia marcescens as a model system.
[3] TssK was confirmed to be essential for effector secretion by the T6SS.
[4] The native protein, although not an integral membrane protein, appeared to localize to the inner membrane, consistent with its presence within a membrane-anchored assembly.
[5] Recombinant TssK purified from S. marcescens was found to exist in several stable oligomeric forms, namely trimer, hexamer and higher-order species.
[6] Native-level purification of TssK identified TssF and TssG as interacting proteins.
[7] TssF and TssG, conserved T6SS components of unknown function, were required for T6SS activity, but not for correct localization of TssK. A complex containing TssK, TssF and TssG was subsequently purified in vitro, confirming that these three proteins form a new subcomplex within the T6SS.
[8] Our findings provide new insight into the T6SS assembly, allowing us to propose a model whereby TssK recruits TssFG into the membrane-associated T6SS complex and different oligomeric states of TssK may contribute to the dynamic mechanism of the system.
DOC 4406819 — PAAR-repeat proteins sharpen and diversify the Type VI secretion system spike
[0] The bacterial type VI secretion system (T6SS) is a large multicomponent, dynamic macromolecular machine that has an important role in the ecology of many Gram-negative bacteria.
[1] T6SS is responsible for translocation of a wide range of toxic effector molecules, allowing predatory cells to kill both prokaryotic as well as eukaryotic prey cells.
[2] The T6SS organelle is functionally analogous to contractile tails of bacteriophages and is thought to attack cells by initially penetrating them with a trimeric protein complex called the VgrG spike.
[3] Neither the exact protein composition of the T6SS organelle nor the mechanisms of effector selection and delivery are known.
[4] Here we report that proteins from the PAAR (proline-alanine-alanine-arginine) repeat superfamily form a sharp conical extension on the VgrG spike, which is further involved in attaching effector domains to the spike.
[5] The crystal structures of two PAAR-repeat proteins bound to VgrG-like partners show that these proteins sharpen the tip of the T6SS spike complex.
[6] We demonstrate that PAAR proteins are essential for T6SS-mediated secretion and target cell killing by Vibrio cholerae and Acinetobacter baylyi.
[7] Our results indicate a new model of the T6SS organelle in which the VgrG-PAAR spike complex is decorated with multiple effectors that are delivered simultaneously into target cells in a single contraction-driven translocation event.
DOC 7145763 — Tit-for-Tat: Type VI Secretion System Counterattack during Bacterial Cell-Cell Interactions
[0] The bacterial type VI secretion system (T6SS) is a dynamic organelle that bacteria use to target prey cells for inhibition via translocation of effector proteins.
[1] Time-lapse fluorescence microscopy has documented striking dynamics of opposed T6SS organelles in adjacent sister cells of Pseudomonas aeruginosa.
[2] Such cell-cell interactions have been termed "T6SS dueling" and likely reflect a biological process that is driven by T6SS antibacterial attack.
[3] Here, we show that T6SS dueling behavior strongly influences the ability of P. aeruginosa to prey upon heterologous bacterial species.
[4] We show that, in the case of P. aeruginosa, T6SS-dependent killing of either Vibrio cholerae or Acinetobacter baylyi is greatly stimulated by T6SS activity occurring in those prey species.
[5] Our data suggest that, in P. aeruginosa, T6SS organelle assembly and lethal counterattack are regulated by a signal that corresponds to the point of attack of the T6SS apparatus elaborated by a second aggressive T6SS(+) bacterial cell.
[6] PAPERFLICK:
```
**RRF**
```text
DOC 27731651 — A view to a kill: the bacterial type VI secretion system.
[0] The bacterial type VI secretion system (T6SS) is an organelle that is structurally and mechanistically analogous to an intracellular membrane-attached contractile phage tail.
[1] Recent studies determined that a rapid conformational change in the structure of a sheath protein complex propels T6SS spike and tube components along with antibacterial and antieukaryotic effectors out of predatory T6SS(+) cells and into prey cells.
[2] The contracted organelle is then recycled in an ATP-dependent process.
[3] T6SS is regulated at transcriptional and posttranslational levels, the latter involving detection of membrane perturbation in some species.
[4] In addition to directly targeting eukaryotic cells, the T6SS can also target other bacteria coinfecting a mammalian host, highlighting the importance of the T6SS not only for bacterial survival in environmental ecosystems, but also in the context of infection and disease.
[5] This review highlights these and other advances in our understanding of the structure, mechanical function, assembly, and regulation of the T6SS.
DOC 7481159 — Biochemical analysis of TssK, a core component of the bacterial Type VI secretion system, reveals distinct oligomeric states of TssK and identifies a TssK–TssFG subcomplex
[0] Gram-negative bacteria use the Type VI secretion system (T6SS) to inject toxic proteins into rival bacteria or eukaryotic cells.
[1] However, the mechanism of the T6SS is incompletely understood.
[2] In the present study, we investigated a conserved component of the T6SS, TssK, using the antibacterial T6SS of Serratia marcescens as a model system.
[3] TssK was confirmed to be essential for effector secretion by the T6SS.
[4] The native protein, although not an integral membrane protein, appeared to localize to the inner membrane, consistent with its presence within a membrane-anchored assembly.
[5] Recombinant TssK purified from S. marcescens was found to exist in several stable oligomeric forms, namely trimer, hexamer and higher-order species.
[6] Native-level purification of TssK identified TssF and TssG as interacting proteins.
[7] TssF and TssG, conserved T6SS components of unknown function, were required for T6SS activity, but not for correct localization of TssK. A complex containing TssK, TssF and TssG was subsequently purified in vitro, confirming that these three proteins form a new subcomplex within the T6SS.
[8] Our findings provide new insight into the T6SS assembly, allowing us to propose a model whereby TssK recruits TssFG into the membrane-associated T6SS complex and different oligomeric states of TssK may contribute to the dynamic mechanism of the system.
DOC 4406819 — PAAR-repeat proteins sharpen and diversify the Type VI secretion system spike
[0] The bacterial type VI secretion system (T6SS) is a large multicomponent, dynamic macromolecular machine that has an important role in the ecology of many Gram-negative bacteria.
[1] T6SS is responsible for translocation of a wide range of toxic effector molecules, allowing predatory cells to kill both prokaryotic as well as eukaryotic prey cells.
[2] The T6SS organelle is functionally analogous to contractile tails of bacteriophages and is thought to attack cells by initially penetrating them with a trimeric protein complex called the VgrG spike.
[3] Neither the exact protein composition of the T6SS organelle nor the mechanisms of effector selection and delivery are known.
[4] Here we report that proteins from the PAAR (proline-alanine-alanine-arginine) repeat superfamily form a sharp conical extension on the VgrG spike, which is further involved in attaching effector domains to the spike.
[5] The crystal structures of two PAAR-repeat proteins bound to VgrG-like partners show that these proteins sharpen the tip of the T6SS spike complex.
[6] We demonstrate that PAAR proteins are essential for T6SS-mediated secretion and target cell killing by Vibrio cholerae and Acinetobacter baylyi.
[7] Our results indicate a new model of the T6SS organelle in which the VgrG-PAAR spike complex is decorated with multiple effectors that are delivered simultaneously into target cells in a single contraction-driven translocation event.
```
**RRF + CE**
```text
DOC 4406819 — PAAR-repeat proteins sharpen and diversify the Type VI secretion system spike
[0] The bacterial type VI secretion system (T6SS) is a large multicomponent, dynamic macromolecular machine that has an important role in the ecology of many Gram-negative bacteria.
[1] T6SS is responsible for translocation of a wide range of toxic effector molecules, allowing predatory cells to kill both prokaryotic as well as eukaryotic prey cells.
[2] The T6SS organelle is functionally analogous to contractile tails of bacteriophages and is thought to attack cells by initially penetrating them with a trimeric protein complex called the VgrG spike.
[3] Neither the exact protein composition of the T6SS organelle nor the mechanisms of effector selection and delivery are known.
[4] Here we report that proteins from the PAAR (proline-alanine-alanine-arginine) repeat superfamily form a sharp conical extension on the VgrG spike, which is further involved in attaching effector domains to the spike.
[5] The crystal structures of two PAAR-repeat proteins bound to VgrG-like partners show that these proteins sharpen the tip of the T6SS spike complex.
[6] We demonstrate that PAAR proteins are essential for T6SS-mediated secretion and target cell killing by Vibrio cholerae and Acinetobacter baylyi.
[7] Our results indicate a new model of the T6SS organelle in which the VgrG-PAAR spike complex is decorated with multiple effectors that are delivered simultaneously into target cells in a single contraction-driven translocation event.
DOC 27731651 — A view to a kill: the bacterial type VI secretion system.
[0] The bacterial type VI secretion system (T6SS) is an organelle that is structurally and mechanistically analogous to an intracellular membrane-attached contractile phage tail.
[1] Recent studies determined that a rapid conformational change in the structure of a sheath protein complex propels T6SS spike and tube components along with antibacterial and antieukaryotic effectors out of predatory T6SS(+) cells and into prey cells.
[2] The contracted organelle is then recycled in an ATP-dependent process.
[3] T6SS is regulated at transcriptional and posttranslational levels, the latter involving detection of membrane perturbation in some species.
[4] In addition to directly targeting eukaryotic cells, the T6SS can also target other bacteria coinfecting a mammalian host, highlighting the importance of the T6SS not only for bacterial survival in environmental ecosystems, but also in the context of infection and disease.
[5] This review highlights these and other advances in our understanding of the structure, mechanical function, assembly, and regulation of the T6SS.
DOC 7481159 — Biochemical analysis of TssK, a core component of the bacterial Type VI secretion system, reveals distinct oligomeric states of TssK and identifies a TssK–TssFG subcomplex
[0] Gram-negative bacteria use the Type VI secretion system (T6SS) to inject toxic proteins into rival bacteria or eukaryotic cells.
[1] However, the mechanism of the T6SS is incompletely understood.
[2] In the present study, we investigated a conserved component of the T6SS, TssK, using the antibacterial T6SS of Serratia marcescens as a model system.
[3] TssK was confirmed to be essential for effector secretion by the T6SS.
[4] The native protein, although not an integral membrane protein, appeared to localize to the inner membrane, consistent with its presence within a membrane-anchored assembly.
[5] Recombinant TssK purified from S. marcescens was found to exist in several stable oligomeric forms, namely trimer, hexamer and higher-order species.
[6] Native-level purification of TssK identified TssF and TssG as interacting proteins.
[7] TssF and TssG, conserved T6SS components of unknown function, were required for T6SS activity, but not for correct localization of TssK. A complex containing TssK, TssF and TssG was subsequently purified in vitro, confirming that these three proteins form a new subcomplex within the T6SS.
[8] Our findings provide new insight into the T6SS assembly, allowing us to propose a model whereby TssK recruits TssFG into the membrane-associated T6SS complex and different oligomeric states of TssK may contribute to the dynamic mechanism of the system.
```
### Ответы модели
**Dense**
status=completed, parse=valid, predicted=NOINFO, correct_label=False, correct_citation=False

```json
{
  "label": "NOINFO",
  "doc_id": null,
  "sentences": []
}
```
**RRF**
status=completed, parse=valid, predicted=SUPPORT, correct_label=True, correct_citation=False

```json
{
  "label": "SUPPORT",
  "doc_id": "4406819",
  "sentences": [
    5
  ]
}
```
**RRF + CE**
status=completed, parse=valid, predicted=SUPPORT, correct_label=True, correct_citation=True

```json
{
  "label": "SUPPORT",
  "doc_id": "4406819",
  "sentences": [
    7
  ]
}
```
### Этап потери/восстановления свидетельства
Сопоставьте ранги исходных списков, вклад RRF, порядок cross-encoder, фактически переданные sentence IDs и валидацию ссылки в ответе. BM25-only generation не входит в план 180 вызовов ЛР3, поэтому отдельный ответ BM25 не придумывается.


## Dense нашёл rationale в top-3, BM25 — нет

**Claim 756 / gold=SUPPORT:** Many proteins in human cells can be post-translationally modified at lysine residues via acetylation.



### Полные исходные top-20 lists
**Dense**
1. doc_id=27134527 score=0.82990474
2. doc_id=17919731 score=0.81224704
3. doc_id=2831620 score=0.80136943
4. doc_id=8646760 score=0.78307939
5. doc_id=6669242 score=0.75489396
6. doc_id=12172346 score=0.73267347
7. doc_id=32638085 score=0.72653162
8. doc_id=36180468 score=0.72156751
9. doc_id=4361990 score=0.72068179
10. doc_id=16242975 score=0.72063500
11. doc_id=25901598 score=0.72056186
12. doc_id=1748921 score=0.71772194
13. doc_id=503050 score=0.71445328
14. doc_id=12217662 score=0.71284258
15. doc_id=17911973 score=0.70887446
16. doc_id=25515662 score=0.70830649
17. doc_id=984825 score=0.70618129
18. doc_id=22036571 score=0.70512164
19. doc_id=3052213 score=0.70432413
20. doc_id=7042304 score=0.70389426
**BM25**
1. doc_id=17919731 score=36.80328684
2. doc_id=27134527 score=31.89130869
3. doc_id=3230361 score=28.18000118
4. doc_id=175735 score=26.67379908
5. doc_id=8646760 score=23.43416335
6. doc_id=25606339 score=22.45948984
7. doc_id=12588500 score=21.69472777
8. doc_id=12172346 score=21.59266777
9. doc_id=25901598 score=21.06659764
10. doc_id=2831620 score=19.33851364
11. doc_id=3829232 score=18.58360893
12. doc_id=22036571 score=17.78122674
13. doc_id=12225214 score=16.96987286
14. doc_id=42267740 score=16.84341148
15. doc_id=40447899 score=16.12409901
16. doc_id=1243475 score=15.59114858
17. doc_id=1744752 score=15.48175403
18. doc_id=19099739 score=15.26778604
19. doc_id=17648235 score=15.18181482
20. doc_id=502591 score=14.98742098
**RRF с вкладами обоих методов**
1. doc_id=17919731 RRF=0.03252247 (Dense rank=2, +0.01612903; BM25 rank=1, +0.01639344)
2. doc_id=27134527 RRF=0.03252247 (Dense rank=1, +0.01639344; BM25 rank=2, +0.01612903)
3. doc_id=8646760 RRF=0.03100962 (Dense rank=4, +0.01562500; BM25 rank=5, +0.01538462)
4. doc_id=2831620 RRF=0.03015873 (Dense rank=3, +0.01587302; BM25 rank=10, +0.01428571)
5. doc_id=12172346 RRF=0.02985740 (Dense rank=6, +0.01515152; BM25 rank=8, +0.01470588)
6. doc_id=25901598 RRF=0.02857726 (Dense rank=11, +0.01408451; BM25 rank=9, +0.01449275)
7. doc_id=22036571 RRF=0.02670940 (Dense rank=18, +0.01282051; BM25 rank=12, +0.01388889)
8. doc_id=3230361 RRF=0.01587302 (Dense rank=None, +0.00000000; BM25 rank=3, +0.01587302)
9. doc_id=175735 RRF=0.01562500 (Dense rank=None, +0.00000000; BM25 rank=4, +0.01562500)
10. doc_id=6669242 RRF=0.01538462 (Dense rank=5, +0.01538462; BM25 rank=None, +0.00000000)
11. doc_id=25606339 RRF=0.01515152 (Dense rank=None, +0.00000000; BM25 rank=6, +0.01515152)
12. doc_id=12588500 RRF=0.01492537 (Dense rank=None, +0.00000000; BM25 rank=7, +0.01492537)
13. doc_id=32638085 RRF=0.01492537 (Dense rank=7, +0.01492537; BM25 rank=None, +0.00000000)
14. doc_id=36180468 RRF=0.01470588 (Dense rank=8, +0.01470588; BM25 rank=None, +0.00000000)
15. doc_id=4361990 RRF=0.01449275 (Dense rank=9, +0.01449275; BM25 rank=None, +0.00000000)
16. doc_id=16242975 RRF=0.01428571 (Dense rank=10, +0.01428571; BM25 rank=None, +0.00000000)
17. doc_id=3829232 RRF=0.01408451 (Dense rank=None, +0.00000000; BM25 rank=11, +0.01408451)
18. doc_id=1748921 RRF=0.01388889 (Dense rank=12, +0.01388889; BM25 rank=None, +0.00000000)
19. doc_id=503050 RRF=0.01369863 (Dense rank=13, +0.01369863; BM25 rank=None, +0.00000000)
20. doc_id=12225214 RRF=0.01369863 (Dense rank=None, +0.00000000; BM25 rank=13, +0.01369863)
**RRF + cross-encoder**
1. doc_id=27134527 CE=5.986681; RRF=0.03252247 (Dense rank=1; BM25 rank=2)
2. doc_id=17919731 CE=5.550571; RRF=0.03252247 (Dense rank=2; BM25 rank=1)
3. doc_id=25901598 CE=3.209073; RRF=0.02857726 (Dense rank=11; BM25 rank=9)
4. doc_id=2831620 CE=2.965200; RRF=0.03015873 (Dense rank=3; BM25 rank=10)
5. doc_id=8646760 CE=2.961894; RRF=0.03100962 (Dense rank=4; BM25 rank=5)
6. doc_id=22036571 CE=1.316138; RRF=0.02670940 (Dense rank=18; BM25 rank=12)
7. doc_id=175735 CE=0.727707; RRF=0.01562500 (Dense rank=None; BM25 rank=4)
8. doc_id=12172346 CE=0.405159; RRF=0.02985740 (Dense rank=6; BM25 rank=8)
9. doc_id=25606339 CE=-0.572547; RRF=0.01515152 (Dense rank=None; BM25 rank=6)
10. doc_id=3230361 CE=-1.033794; RRF=0.01587302 (Dense rank=None; BM25 rank=3)
11. doc_id=6669242 CE=-1.590796; RRF=0.01538462 (Dense rank=5; BM25 rank=None)
12. doc_id=16242975 CE=-1.924894; RRF=0.01428571 (Dense rank=10; BM25 rank=None)
13. doc_id=1748921 CE=-2.435867; RRF=0.01388889 (Dense rank=12; BM25 rank=None)
14. doc_id=12588500 CE=-2.629358; RRF=0.01492537 (Dense rank=None; BM25 rank=7)
15. doc_id=32638085 CE=-3.502239; RRF=0.01492537 (Dense rank=7; BM25 rank=None)
16. doc_id=36180468 CE=-3.649599; RRF=0.01470588 (Dense rank=8; BM25 rank=None)
17. doc_id=12225214 CE=-3.704811; RRF=0.01369863 (Dense rank=None; BM25 rank=13)
18. doc_id=4361990 CE=-4.246636; RRF=0.01449275 (Dense rank=9; BM25 rank=None)
19. doc_id=503050 CE=-4.293361; RRF=0.01369863 (Dense rank=13; BM25 rank=None)
20. doc_id=3829232 CE=-4.983001; RRF=0.01408451 (Dense rank=None; BM25 rank=11)
### Эталонное обоснование (doc_id и sentence IDs из разметки)
DOC 2831620 / SUPPORT: sentence IDs [0]
### Переданные предложения (top-3 после сборки бюджета 2048)
**Dense**
```text
DOC 27134527 — The growing landscape of lysine acetylation links metabolism and cell signalling
[0] Lysine acetylation is a conserved protein post-translational modification that links acetyl-coenzyme A metabolism and cellular signalling.
[1] Recent advances in the identification and quantification of lysine acetylation by mass spectrometry have increased our understanding of lysine acetylation, implicating it in many biological processes through the regulation of protein interactions, activity and localization.
[2] In addition, proteins are frequently modified by other types of acylations, such as formylation, butyrylation, propionylation, succinylation, malonylation, myristoylation, glutarylation and crotonylation.
[3] The intricate link between lysine acylation and cellular metabolism has been clarified by the occurrence of several such metabolite-sensitive acylations and their selective removal by sirtuin deacylases.
[4] These emerging findings point to new functions for different lysine acylations and deacylating enzymes and also highlight the mechanisms by which acetylation regulates various cellular processes.
DOC 17919731 — BRIEFINGS IN FUNCTIONAL GENOMICS AND PROTEOMICS. VOL 5. NO 3. 209^221 doi:10.1093/bfgp/ell028 Histone acetylation in gene regulation
[0] Genetic information is packaged in the highly dynamic nucleoprotein structure called chromatin.
[1] Many biological processes are regulated via post-translational modifications of key proteins.
[2] Acetylation of lysine residues at the N-terminal histone tails is one of the most studied covalent modifications influencing gene regulation in eukaryotic cells.
[3] This review focuses on the role of enzymes involved in controlling both histone and non-histone proteins acetylation levels in the cell, with particular emphasis on their effects on cancer.
DOC 2831620 — Protein Lysine Acetylated/Deacetylated Enzymes and the Metabolism-Related Diseases
[0] Lysine acetylation is a reversible posttranslational modifcation, an epigenetic phenomenon, referred to as transfer of an acetyl group from acetyl CoA to lysine e- amino group of targeted protein, which is modulated by acetyltransferases (histone/ lysine (K) acetyltransferases, HATs/KATs) and deacetylases (histone/lysine (K) deacetylases, HDACs/KDACs).
[1] Lysine acetylation regulates various metabolic processes, such as fatty acid oxidation, Krebs cycle, oxidative phosphorylation, angiogenesis and so on.
[2] Thus disorders of lysine acetylation may be correlated with obesity, diabetes and cardiovascular disease, which are termed as the metabolic complication.
[3] With accumulating studies on proteomic acetylation, lysine acetylation also involves in cell immune status and degenerative diseases, for example, Alzheimer’s disease and Huntington’s disease.
[4] This review primarily summarizes the current studies of lysine acetylation in metabolism modulation and in metabolism-related diseases, such as cardiovascular disease and fat metabolism disorder.
```
**BM25**
```text
DOC 17919731 — BRIEFINGS IN FUNCTIONAL GENOMICS AND PROTEOMICS. VOL 5. NO 3. 209^221 doi:10.1093/bfgp/ell028 Histone acetylation in gene regulation
[0] Genetic information is packaged in the highly dynamic nucleoprotein structure called chromatin.
[1] Many biological processes are regulated via post-translational modifications of key proteins.
[2] Acetylation of lysine residues at the N-terminal histone tails is one of the most studied covalent modifications influencing gene regulation in eukaryotic cells.
[3] This review focuses on the role of enzymes involved in controlling both histone and non-histone proteins acetylation levels in the cell, with particular emphasis on their effects on cancer.
DOC 27134527 — The growing landscape of lysine acetylation links metabolism and cell signalling
[0] Lysine acetylation is a conserved protein post-translational modification that links acetyl-coenzyme A metabolism and cellular signalling.
[1] Recent advances in the identification and quantification of lysine acetylation by mass spectrometry have increased our understanding of lysine acetylation, implicating it in many biological processes through the regulation of protein interactions, activity and localization.
[2] In addition, proteins are frequently modified by other types of acylations, such as formylation, butyrylation, propionylation, succinylation, malonylation, myristoylation, glutarylation and crotonylation.
[3] The intricate link between lysine acylation and cellular metabolism has been clarified by the occurrence of several such metabolite-sensitive acylations and their selective removal by sirtuin deacylases.
[4] These emerging findings point to new functions for different lysine acylations and deacylating enzymes and also highlight the mechanisms by which acetylation regulates various cellular processes.
DOC 3230361 — Generation and characterization of methyl-lysine histone antibodies.
[0] Publisher Summary This chapter summarizes the development and characterization of rabbit polyclonal antibodies named histone that are directed against the methylated H3-K9 position.
[1] It provides protocols for peptide design, rabbit immunizations, and quality controls of methyl-lysine histone antibodies, followed by their in vivo characterization using indirect IF of inter-and metaphase chromatin in wild-type (wt) and mutant mouse cells that are deficient for the Suv39h histone methyltransferases (HMTases).
[2] Histone amino-termini (tails) protrude from the nucleosome core and are subject to a variety of post-translational modifications, including acetylation (on lysine residues), phosphorylation (on serine and threonine residues), methylation (on lysine and arginine residues), ubiquitination (on lysine residues), and ADP-ribosylation (on glutamic acid residues).
[3] In addition to their structural roles, histones play important functions in the control of gene expression by regulating access to the underlying nucleosomal template.
[4] It is without doubt that the development of high-quality, position-specific methyl-lysine histone antibodies can provide important tools for the further decoding of the epigenetic information, which is in part, indexed by distinct methylation states of selective lysine residues in the histone amino-termini.
[5] A comparative analysis indicates significant discrepancies in the specificity and avidity of the available methyl-lysine histone antibodies and highlights the need for extensive quality controls, such that experimental data can be correctly interpreted despite the exquisite complexity of histone lysine methylation.
```
**RRF**
```text
DOC 17919731 — BRIEFINGS IN FUNCTIONAL GENOMICS AND PROTEOMICS. VOL 5. NO 3. 209^221 doi:10.1093/bfgp/ell028 Histone acetylation in gene regulation
[0] Genetic information is packaged in the highly dynamic nucleoprotein structure called chromatin.
[1] Many biological processes are regulated via post-translational modifications of key proteins.
[2] Acetylation of lysine residues at the N-terminal histone tails is one of the most studied covalent modifications influencing gene regulation in eukaryotic cells.
[3] This review focuses on the role of enzymes involved in controlling both histone and non-histone proteins acetylation levels in the cell, with particular emphasis on their effects on cancer.
DOC 27134527 — The growing landscape of lysine acetylation links metabolism and cell signalling
[0] Lysine acetylation is a conserved protein post-translational modification that links acetyl-coenzyme A metabolism and cellular signalling.
[1] Recent advances in the identification and quantification of lysine acetylation by mass spectrometry have increased our understanding of lysine acetylation, implicating it in many biological processes through the regulation of protein interactions, activity and localization.
[2] In addition, proteins are frequently modified by other types of acylations, such as formylation, butyrylation, propionylation, succinylation, malonylation, myristoylation, glutarylation and crotonylation.
[3] The intricate link between lysine acylation and cellular metabolism has been clarified by the occurrence of several such metabolite-sensitive acylations and their selective removal by sirtuin deacylases.
[4] These emerging findings point to new functions for different lysine acylations and deacylating enzymes and also highlight the mechanisms by which acetylation regulates various cellular processes.
DOC 8646760 — Identification and Functional Characterization of N-Terminally Acetylated Proteins in Drosophila melanogaster
[0] Protein modifications play a major role for most biological processes in living organisms.
[1] Amino-terminal acetylation of proteins is a common modification found throughout the tree of life: the N-terminus of a nascent polypeptide chain becomes co-translationally acetylated, often after the removal of the initiating methionine residue.
[2] While the enzymes and protein complexes involved in these processes have been extensively studied, only little is known about the biological function of such N-terminal modification events.
[3] To identify common principles of N-terminal acetylation, we analyzed the amino-terminal peptides from proteins extracted from Drosophila Kc167 cells.
[4] We detected more than 1,200 mature protein N-termini and could show that N-terminal acetylation occurs in insects with a similar frequency as in humans.
[5] As the sole true determinant for N-terminal acetylation we could extract the (X)PX rule that indicates the prevention of acetylation under all circumstances.
[6] We could show that this rule can be used to genetically engineer a protein to study the biological relevance of the presence or absence of an acetyl group, thereby generating a generic assay to probe the functional importance of N-terminal acetylation.
[7] We applied the assay by expressing mutated proteins as transgenes in cell lines and in flies.
[8] Here, we present a straightforward strategy to systematically study the functional relevance of N-terminal acetylations in cells and whole organisms.
[9] Since the (X)PX rule seems to be of general validity in lower as well as higher eukaryotes, we propose that it can be used to study the function of N-terminal acetylation in all species.
```
**RRF + CE**
```text
DOC 27134527 — The growing landscape of lysine acetylation links metabolism and cell signalling
[0] Lysine acetylation is a conserved protein post-translational modification that links acetyl-coenzyme A metabolism and cellular signalling.
[1] Recent advances in the identification and quantification of lysine acetylation by mass spectrometry have increased our understanding of lysine acetylation, implicating it in many biological processes through the regulation of protein interactions, activity and localization.
[2] In addition, proteins are frequently modified by other types of acylations, such as formylation, butyrylation, propionylation, succinylation, malonylation, myristoylation, glutarylation and crotonylation.
[3] The intricate link between lysine acylation and cellular metabolism has been clarified by the occurrence of several such metabolite-sensitive acylations and their selective removal by sirtuin deacylases.
[4] These emerging findings point to new functions for different lysine acylations and deacylating enzymes and also highlight the mechanisms by which acetylation regulates various cellular processes.
DOC 17919731 — BRIEFINGS IN FUNCTIONAL GENOMICS AND PROTEOMICS. VOL 5. NO 3. 209^221 doi:10.1093/bfgp/ell028 Histone acetylation in gene regulation
[0] Genetic information is packaged in the highly dynamic nucleoprotein structure called chromatin.
[1] Many biological processes are regulated via post-translational modifications of key proteins.
[2] Acetylation of lysine residues at the N-terminal histone tails is one of the most studied covalent modifications influencing gene regulation in eukaryotic cells.
[3] This review focuses on the role of enzymes involved in controlling both histone and non-histone proteins acetylation levels in the cell, with particular emphasis on their effects on cancer.
DOC 25901598 — An acetylation switch in p53 mediates holo-TFIID recruitment.
[0] Posttranslational modifications mediate important regulatory functions in biology.
[1] The acetylation of the p53 transcription factor, for example, promotes transcriptional activation of target genes including p21.
[2] Here we show that the acetylation of two lysine residues in p53 promotes recruitment of the TFIID subunit TAF1 to the p21 promoter through its bromodomains.
[3] UV irradiation of cells diacetylates p53 at lysines 373 and 382, which in turn recruits TAF1 to a distal p53-binding site on the p21 promoter prior to looping to the core promoter.
[4] Disruption of acetyl-p53/bromodomain interaction inhibits TAF1 recruitment to both the distal p53-binding site and the core promoter.
[5] Further, the TFIID subunits TAF4, TAF5, and TBP are detected on the core promoter prior to TAF1, suggesting that, upon DNA damage, distinct subunits of TFIID may be recruited separately to the p21 promoter and that the transcriptional activation depends on posttranslational modification of the p53 transcription factor.
```
### Ответы модели
**Dense**
status=completed, parse=valid, predicted=SUPPORT, correct_label=True, correct_citation=False

```json
{
  "label": "SUPPORT",
  "doc_id": "27134527",
  "sentences": [
    0,
    1,
    4
  ]
}
```
**RRF**
status=completed, parse=valid, predicted=SUPPORT, correct_label=True, correct_citation=False

```json
{
  "label": "SUPPORT",
  "doc_id": "27134527",
  "sentences": [
    0
  ]
}
```
**RRF + CE**
status=completed, parse=valid, predicted=SUPPORT, correct_label=True, correct_citation=False

```json
{
  "label": "SUPPORT",
  "doc_id": "27134527",
  "sentences": [
    0,
    1,
    4
  ]
}
```
### Этап потери/восстановления свидетельства
Сопоставьте ранги исходных списков, вклад RRF, порядок cross-encoder, фактически переданные sentence IDs и валидацию ссылки в ответе. BM25-only generation не входит в план 180 вызовов ЛР3, поэтому отдельный ответ BM25 не придумывается.


## RRF изменил top-3 относительно Dense и/или BM25

**Claim 1089 / gold=SUPPORT:** Smc5/6 engagment drives the activation of SUMO E3 ligase Mms21 by ATP-dependent remolding.



### Полные исходные top-20 lists
**Dense**
1. doc_id=17628888 score=0.85574371
2. doc_id=7915836 score=0.79382586
3. doc_id=23577014 score=0.76601779
4. doc_id=9732010 score=0.75399983
5. doc_id=21948782 score=0.74839532
6. doc_id=37204802 score=0.74822479
7. doc_id=7820043 score=0.74014056
8. doc_id=86231298 score=0.73889434
9. doc_id=26083387 score=0.73249990
10. doc_id=11291348 score=0.73217994
11. doc_id=30835854 score=0.72871786
12. doc_id=39637840 score=0.72605973
13. doc_id=143251 score=0.72602600
14. doc_id=39225849 score=0.72554314
15. doc_id=29473081 score=0.72480732
16. doc_id=5436081 score=0.72455311
17. doc_id=7645565 score=0.72453910
18. doc_id=11041152 score=0.72423851
19. doc_id=33063763 score=0.72305053
20. doc_id=37328025 score=0.72251964
**BM25**
1. doc_id=17628888 score=69.69988966
2. doc_id=7915836 score=38.44904902
3. doc_id=7645565 score=29.10066891
4. doc_id=23577014 score=27.76701776
5. doc_id=143251 score=24.39493881
6. doc_id=11903247 score=20.28831665
7. doc_id=6268106 score=16.43761122
8. doc_id=1635872 score=16.42763276
9. doc_id=12225214 score=15.69001401
10. doc_id=14637235 score=15.45193997
11. doc_id=23576726 score=14.86012969
12. doc_id=393001 score=14.19133836
13. doc_id=21948782 score=14.09093618
14. doc_id=9505448 score=13.42514443
15. doc_id=23513818 score=13.28745072
16. doc_id=207972 score=12.87284563
17. doc_id=86231298 score=12.36215705
18. doc_id=4319844 score=11.91991877
19. doc_id=14719322 score=11.87743382
20. doc_id=9225850 score=11.68663403
**RRF с вкладами обоих методов**
1. doc_id=17628888 RRF=0.03278689 (Dense rank=1, +0.01639344; BM25 rank=1, +0.01639344)
2. doc_id=7915836 RRF=0.03225806 (Dense rank=2, +0.01612903; BM25 rank=2, +0.01612903)
3. doc_id=23577014 RRF=0.03149802 (Dense rank=3, +0.01587302; BM25 rank=4, +0.01562500)
4. doc_id=143251 RRF=0.02908325 (Dense rank=13, +0.01369863; BM25 rank=5, +0.01538462)
5. doc_id=21948782 RRF=0.02908325 (Dense rank=5, +0.01538462; BM25 rank=13, +0.01369863)
6. doc_id=7645565 RRF=0.02886003 (Dense rank=17, +0.01298701; BM25 rank=3, +0.01587302)
7. doc_id=86231298 RRF=0.02769290 (Dense rank=8, +0.01470588; BM25 rank=17, +0.01298701)
8. doc_id=9732010 RRF=0.01562500 (Dense rank=4, +0.01562500; BM25 rank=None, +0.00000000)
9. doc_id=11903247 RRF=0.01515152 (Dense rank=None, +0.00000000; BM25 rank=6, +0.01515152)
10. doc_id=37204802 RRF=0.01515152 (Dense rank=6, +0.01515152; BM25 rank=None, +0.00000000)
11. doc_id=6268106 RRF=0.01492537 (Dense rank=None, +0.00000000; BM25 rank=7, +0.01492537)
12. doc_id=7820043 RRF=0.01492537 (Dense rank=7, +0.01492537; BM25 rank=None, +0.00000000)
13. doc_id=1635872 RRF=0.01470588 (Dense rank=None, +0.00000000; BM25 rank=8, +0.01470588)
14. doc_id=12225214 RRF=0.01449275 (Dense rank=None, +0.00000000; BM25 rank=9, +0.01449275)
15. doc_id=26083387 RRF=0.01449275 (Dense rank=9, +0.01449275; BM25 rank=None, +0.00000000)
16. doc_id=11291348 RRF=0.01428571 (Dense rank=10, +0.01428571; BM25 rank=None, +0.00000000)
17. doc_id=14637235 RRF=0.01428571 (Dense rank=None, +0.00000000; BM25 rank=10, +0.01428571)
18. doc_id=23576726 RRF=0.01408451 (Dense rank=None, +0.00000000; BM25 rank=11, +0.01408451)
19. doc_id=30835854 RRF=0.01408451 (Dense rank=11, +0.01408451; BM25 rank=None, +0.00000000)
20. doc_id=393001 RRF=0.01388889 (Dense rank=None, +0.00000000; BM25 rank=12, +0.01388889)
**RRF + cross-encoder**
1. doc_id=17628888 CE=6.876371; RRF=0.03278689 (Dense rank=1; BM25 rank=1)
2. doc_id=7915836 CE=3.411892; RRF=0.03225806 (Dense rank=2; BM25 rank=2)
3. doc_id=23577014 CE=-1.068599; RRF=0.03149802 (Dense rank=3; BM25 rank=4)
4. doc_id=9732010 CE=-1.896040; RRF=0.01562500 (Dense rank=4; BM25 rank=None)
5. doc_id=7645565 CE=-2.013225; RRF=0.02886003 (Dense rank=17; BM25 rank=3)
6. doc_id=393001 CE=-3.310137; RRF=0.01388889 (Dense rank=None; BM25 rank=12)
7. doc_id=12225214 CE=-4.420740; RRF=0.01449275 (Dense rank=None; BM25 rank=9)
8. doc_id=7820043 CE=-4.618818; RRF=0.01492537 (Dense rank=7; BM25 rank=None)
9. doc_id=6268106 CE=-4.622664; RRF=0.01492537 (Dense rank=None; BM25 rank=7)
10. doc_id=21948782 CE=-4.692381; RRF=0.02908325 (Dense rank=5; BM25 rank=13)
11. doc_id=86231298 CE=-4.866260; RRF=0.02769290 (Dense rank=8; BM25 rank=17)
12. doc_id=23576726 CE=-5.116029; RRF=0.01408451 (Dense rank=None; BM25 rank=11)
13. doc_id=143251 CE=-5.202133; RRF=0.02908325 (Dense rank=13; BM25 rank=5)
14. doc_id=30835854 CE=-6.217838; RRF=0.01408451 (Dense rank=11; BM25 rank=None)
15. doc_id=37204802 CE=-6.941936; RRF=0.01515152 (Dense rank=6; BM25 rank=None)
16. doc_id=1635872 CE=-7.034895; RRF=0.01470588 (Dense rank=None; BM25 rank=8)
17. doc_id=11291348 CE=-7.911356; RRF=0.01428571 (Dense rank=10; BM25 rank=None)
18. doc_id=11903247 CE=-8.074365; RRF=0.01515152 (Dense rank=None; BM25 rank=6)
19. doc_id=14637235 CE=-8.629417; RRF=0.01428571 (Dense rank=None; BM25 rank=10)
20. doc_id=26083387 CE=-9.164560; RRF=0.01449275 (Dense rank=9; BM25 rank=None)
### Эталонное обоснование (doc_id и sentence IDs из разметки)
DOC 17628888 / SUPPORT: sentence IDs [7]
### Переданные предложения (top-3 после сборки бюджета 2048)
**Dense**
```text
DOC 17628888 — ATPase-Dependent Control of the Mms21 SUMO Ligase during DNA Repair
[0] Modification of proteins by SUMO is essential for the maintenance of genome integrity.
[1] During DNA replication, the Mms21-branch of the SUMO pathway counteracts recombination intermediates at damaged replication forks, thus facilitating sister chromatid disjunction.
[2] The Mms21 SUMO ligase docks to the arm region of the Smc5 protein in the Smc5/6 complex; together, they cooperate during recombinational DNA repair.
[3] Yet how the activity of the SUMO ligase is controlled remains unknown.
[4] Here we show that the SUMO ligase and the chromosome disjunction functions of Mms21 depend on its docking to an intact and active Smc5/6 complex, indicating that the Smc5/6-Mms21 complex operates as a large SUMO ligase in vivo.
[5] In spite of the physical distance separating the E3 and the nucleotide-binding domains in Smc5/6, Mms21-dependent sumoylation requires binding of ATP to Smc5, a step that is part of the ligase mechanism that assists Ubc9 function.
[6] The communication is enabled by the presence of a conserved disruption in the coiled coil domain of Smc5, pointing to potential conformational changes for SUMO ligase activation.
[7] In accordance, scanning force microscopy of the Smc5-Mms21 heterodimer shows that the molecule is physically remodeled in an ATP-dependent manner.
[8] Our results demonstrate that the ATP-binding activity of the Smc5/6 complex is coordinated with its SUMO ligase, through the coiled coil domain of Smc5 and the physical remodeling of the molecule, to promote sumoylation and chromosome disjunction during DNA repair.
DOC 7915836 — The SMC5/6 complex maintains telomere length in ALT cancer cells through SUMOylation of telomere-binding proteins
[0] Most cancer cells activate telomerase to elongate telomeres and achieve unlimited replicative potential.
[1] Some cancer cells cannot activate telomerase and use telomere homologous recombination (HR) to elongate telomeres, a mechanism termed alternative lengthening of telomeres (ALT).
[2] A hallmark of ALT cells is the recruitment of telomeres to PML bodies (termed APBs).
[3] Here, we show that the SMC5/6 complex localizes to APBs in ALT cells and is required for targeting telomeres to APBs.
[4] The MMS21 SUMO ligase of the SMC5/6 complex SUMOylates multiple telomere-binding proteins, including TRF1 and TRF2.
[5] Inhibition of TRF1 or TRF2 SUMOylation prevents APB formation.
[6] Depletion of SMC5/6 subunits by RNA interference inhibits telomere HR, causing telomere shortening and senescence in ALT cells.
[7] Thus, the SMC5/6 complex facilitates telomere HR and elongation in ALT cells by promoting APB formation through SUMOylation of telomere-binding proteins.
DOC 23577014 — A SUMO-Dependent Protein Network Regulates Chromosome Congression during Oocyte Meiosis
[0] During Caenorhabditis elegans oocyte meiosis, a multi-protein ring complex (RC) localized between homologous chromosomes, promotes chromosome congression through the action of the chromokinesin KLP-19.
[1] While some RC components are known, the mechanism of RC assembly has remained obscure.
[2] We show that SUMO E3 ligase GEI-17/PIAS is required for KLP-19 recruitment to the RC, and proteomic analysis identified KLP-19 as a SUMO substrate in vivo.
[3] In vitro analysis revealed that KLP-19 is efficiently sumoylated in a GEI-17-dependent manner, while GEI-17 undergoes extensive auto-sumoylation.
[4] GEI-17 and another RC component, the kinase BUB-1, contain functional SUMO interaction motifs (SIMs), allowing them to recruit SUMO modified proteins, including KLP-19, into the RC.
[5] Thus, dynamic SUMO modification and the presence of SIMs in RC components generate a SUMO-SIM network that facilitates assembly of the RC.
[6] Our results highlight the importance of SUMO-SIM networks in regulating the assembly of dynamic protein complexes.
```
**BM25**
```text
DOC 17628888 — ATPase-Dependent Control of the Mms21 SUMO Ligase during DNA Repair
[0] Modification of proteins by SUMO is essential for the maintenance of genome integrity.
[1] During DNA replication, the Mms21-branch of the SUMO pathway counteracts recombination intermediates at damaged replication forks, thus facilitating sister chromatid disjunction.
[2] The Mms21 SUMO ligase docks to the arm region of the Smc5 protein in the Smc5/6 complex; together, they cooperate during recombinational DNA repair.
[3] Yet how the activity of the SUMO ligase is controlled remains unknown.
[4] Here we show that the SUMO ligase and the chromosome disjunction functions of Mms21 depend on its docking to an intact and active Smc5/6 complex, indicating that the Smc5/6-Mms21 complex operates as a large SUMO ligase in vivo.
[5] In spite of the physical distance separating the E3 and the nucleotide-binding domains in Smc5/6, Mms21-dependent sumoylation requires binding of ATP to Smc5, a step that is part of the ligase mechanism that assists Ubc9 function.
[6] The communication is enabled by the presence of a conserved disruption in the coiled coil domain of Smc5, pointing to potential conformational changes for SUMO ligase activation.
[7] In accordance, scanning force microscopy of the Smc5-Mms21 heterodimer shows that the molecule is physically remodeled in an ATP-dependent manner.
[8] Our results demonstrate that the ATP-binding activity of the Smc5/6 complex is coordinated with its SUMO ligase, through the coiled coil domain of Smc5 and the physical remodeling of the molecule, to promote sumoylation and chromosome disjunction during DNA repair.
DOC 7915836 — The SMC5/6 complex maintains telomere length in ALT cancer cells through SUMOylation of telomere-binding proteins
[0] Most cancer cells activate telomerase to elongate telomeres and achieve unlimited replicative potential.
[1] Some cancer cells cannot activate telomerase and use telomere homologous recombination (HR) to elongate telomeres, a mechanism termed alternative lengthening of telomeres (ALT).
[2] A hallmark of ALT cells is the recruitment of telomeres to PML bodies (termed APBs).
[3] Here, we show that the SMC5/6 complex localizes to APBs in ALT cells and is required for targeting telomeres to APBs.
[4] The MMS21 SUMO ligase of the SMC5/6 complex SUMOylates multiple telomere-binding proteins, including TRF1 and TRF2.
[5] Inhibition of TRF1 or TRF2 SUMOylation prevents APB formation.
[6] Depletion of SMC5/6 subunits by RNA interference inhibits telomere HR, causing telomere shortening and senescence in ALT cells.
[7] Thus, the SMC5/6 complex facilitates telomere HR and elongation in ALT cells by promoting APB formation through SUMOylation of telomere-binding proteins.
DOC 7645565 — Identifying and Characterizing Interplay between Hepatitis B Virus X Protein and Smc5/6
[0] Hepatitis B X protein (HBx) plays an essential role in the hepatitis B virus (HBV) replication cycle, but the function of HBx has been elusive until recently.
[1] It was recently shown that transcription from the HBV genome (covalently-closed circular DNA, cccDNA) is inhibited by the structural maintenance of chromosome 5/6 complex (Smc5/6), and that a key function of HBx is to redirect the DNA-damage binding protein 1 (DDB1) E3 ubiquitin ligase to target this complex for degradation.
[2] By doing so, HBx alleviates transcriptional repression by Smc5/6 and stimulates HBV gene expression.
[3] In this review, we discuss in detail how the interplay between HBx and Smc5/6 was identified and characterized.
[4] We also discuss what is known regarding the repression of cccDNA transcription by Smc5/6, the timing of HBx expression, and the potential role of HBx in promoting hepatocellular carcinoma (HCC).
```
**RRF**
```text
DOC 17628888 — ATPase-Dependent Control of the Mms21 SUMO Ligase during DNA Repair
[0] Modification of proteins by SUMO is essential for the maintenance of genome integrity.
[1] During DNA replication, the Mms21-branch of the SUMO pathway counteracts recombination intermediates at damaged replication forks, thus facilitating sister chromatid disjunction.
[2] The Mms21 SUMO ligase docks to the arm region of the Smc5 protein in the Smc5/6 complex; together, they cooperate during recombinational DNA repair.
[3] Yet how the activity of the SUMO ligase is controlled remains unknown.
[4] Here we show that the SUMO ligase and the chromosome disjunction functions of Mms21 depend on its docking to an intact and active Smc5/6 complex, indicating that the Smc5/6-Mms21 complex operates as a large SUMO ligase in vivo.
[5] In spite of the physical distance separating the E3 and the nucleotide-binding domains in Smc5/6, Mms21-dependent sumoylation requires binding of ATP to Smc5, a step that is part of the ligase mechanism that assists Ubc9 function.
[6] The communication is enabled by the presence of a conserved disruption in the coiled coil domain of Smc5, pointing to potential conformational changes for SUMO ligase activation.
[7] In accordance, scanning force microscopy of the Smc5-Mms21 heterodimer shows that the molecule is physically remodeled in an ATP-dependent manner.
[8] Our results demonstrate that the ATP-binding activity of the Smc5/6 complex is coordinated with its SUMO ligase, through the coiled coil domain of Smc5 and the physical remodeling of the molecule, to promote sumoylation and chromosome disjunction during DNA repair.
DOC 7915836 — The SMC5/6 complex maintains telomere length in ALT cancer cells through SUMOylation of telomere-binding proteins
[0] Most cancer cells activate telomerase to elongate telomeres and achieve unlimited replicative potential.
[1] Some cancer cells cannot activate telomerase and use telomere homologous recombination (HR) to elongate telomeres, a mechanism termed alternative lengthening of telomeres (ALT).
[2] A hallmark of ALT cells is the recruitment of telomeres to PML bodies (termed APBs).
[3] Here, we show that the SMC5/6 complex localizes to APBs in ALT cells and is required for targeting telomeres to APBs.
[4] The MMS21 SUMO ligase of the SMC5/6 complex SUMOylates multiple telomere-binding proteins, including TRF1 and TRF2.
[5] Inhibition of TRF1 or TRF2 SUMOylation prevents APB formation.
[6] Depletion of SMC5/6 subunits by RNA interference inhibits telomere HR, causing telomere shortening and senescence in ALT cells.
[7] Thus, the SMC5/6 complex facilitates telomere HR and elongation in ALT cells by promoting APB formation through SUMOylation of telomere-binding proteins.
DOC 23577014 — A SUMO-Dependent Protein Network Regulates Chromosome Congression during Oocyte Meiosis
[0] During Caenorhabditis elegans oocyte meiosis, a multi-protein ring complex (RC) localized between homologous chromosomes, promotes chromosome congression through the action of the chromokinesin KLP-19.
[1] While some RC components are known, the mechanism of RC assembly has remained obscure.
[2] We show that SUMO E3 ligase GEI-17/PIAS is required for KLP-19 recruitment to the RC, and proteomic analysis identified KLP-19 as a SUMO substrate in vivo.
[3] In vitro analysis revealed that KLP-19 is efficiently sumoylated in a GEI-17-dependent manner, while GEI-17 undergoes extensive auto-sumoylation.
[4] GEI-17 and another RC component, the kinase BUB-1, contain functional SUMO interaction motifs (SIMs), allowing them to recruit SUMO modified proteins, including KLP-19, into the RC.
[5] Thus, dynamic SUMO modification and the presence of SIMs in RC components generate a SUMO-SIM network that facilitates assembly of the RC.
[6] Our results highlight the importance of SUMO-SIM networks in regulating the assembly of dynamic protein complexes.
```
**RRF + CE**
```text
DOC 17628888 — ATPase-Dependent Control of the Mms21 SUMO Ligase during DNA Repair
[0] Modification of proteins by SUMO is essential for the maintenance of genome integrity.
[1] During DNA replication, the Mms21-branch of the SUMO pathway counteracts recombination intermediates at damaged replication forks, thus facilitating sister chromatid disjunction.
[2] The Mms21 SUMO ligase docks to the arm region of the Smc5 protein in the Smc5/6 complex; together, they cooperate during recombinational DNA repair.
[3] Yet how the activity of the SUMO ligase is controlled remains unknown.
[4] Here we show that the SUMO ligase and the chromosome disjunction functions of Mms21 depend on its docking to an intact and active Smc5/6 complex, indicating that the Smc5/6-Mms21 complex operates as a large SUMO ligase in vivo.
[5] In spite of the physical distance separating the E3 and the nucleotide-binding domains in Smc5/6, Mms21-dependent sumoylation requires binding of ATP to Smc5, a step that is part of the ligase mechanism that assists Ubc9 function.
[6] The communication is enabled by the presence of a conserved disruption in the coiled coil domain of Smc5, pointing to potential conformational changes for SUMO ligase activation.
[7] In accordance, scanning force microscopy of the Smc5-Mms21 heterodimer shows that the molecule is physically remodeled in an ATP-dependent manner.
[8] Our results demonstrate that the ATP-binding activity of the Smc5/6 complex is coordinated with its SUMO ligase, through the coiled coil domain of Smc5 and the physical remodeling of the molecule, to promote sumoylation and chromosome disjunction during DNA repair.
DOC 7915836 — The SMC5/6 complex maintains telomere length in ALT cancer cells through SUMOylation of telomere-binding proteins
[0] Most cancer cells activate telomerase to elongate telomeres and achieve unlimited replicative potential.
[1] Some cancer cells cannot activate telomerase and use telomere homologous recombination (HR) to elongate telomeres, a mechanism termed alternative lengthening of telomeres (ALT).
[2] A hallmark of ALT cells is the recruitment of telomeres to PML bodies (termed APBs).
[3] Here, we show that the SMC5/6 complex localizes to APBs in ALT cells and is required for targeting telomeres to APBs.
[4] The MMS21 SUMO ligase of the SMC5/6 complex SUMOylates multiple telomere-binding proteins, including TRF1 and TRF2.
[5] Inhibition of TRF1 or TRF2 SUMOylation prevents APB formation.
[6] Depletion of SMC5/6 subunits by RNA interference inhibits telomere HR, causing telomere shortening and senescence in ALT cells.
[7] Thus, the SMC5/6 complex facilitates telomere HR and elongation in ALT cells by promoting APB formation through SUMOylation of telomere-binding proteins.
DOC 23577014 — A SUMO-Dependent Protein Network Regulates Chromosome Congression during Oocyte Meiosis
[0] During Caenorhabditis elegans oocyte meiosis, a multi-protein ring complex (RC) localized between homologous chromosomes, promotes chromosome congression through the action of the chromokinesin KLP-19.
[1] While some RC components are known, the mechanism of RC assembly has remained obscure.
[2] We show that SUMO E3 ligase GEI-17/PIAS is required for KLP-19 recruitment to the RC, and proteomic analysis identified KLP-19 as a SUMO substrate in vivo.
[3] In vitro analysis revealed that KLP-19 is efficiently sumoylated in a GEI-17-dependent manner, while GEI-17 undergoes extensive auto-sumoylation.
[4] GEI-17 and another RC component, the kinase BUB-1, contain functional SUMO interaction motifs (SIMs), allowing them to recruit SUMO modified proteins, including KLP-19, into the RC.
[5] Thus, dynamic SUMO modification and the presence of SIMs in RC components generate a SUMO-SIM network that facilitates assembly of the RC.
[6] Our results highlight the importance of SUMO-SIM networks in regulating the assembly of dynamic protein complexes.
```
### Ответы модели
**Dense**
status=completed, parse=valid, predicted=SUPPORT, correct_label=True, correct_citation=True

```json
{
  "label": "SUPPORT",
  "doc_id": "17628888",
  "sentences": [
    5,
    7
  ]
}
```
**RRF**
status=completed, parse=valid, predicted=SUPPORT, correct_label=True, correct_citation=True

```json
{
  "label": "SUPPORT",
  "doc_id": "17628888",
  "sentences": [
    5,
    7
  ]
}
```
**RRF + CE**
status=completed, parse=valid, predicted=SUPPORT, correct_label=True, correct_citation=True

```json
{
  "label": "SUPPORT",
  "doc_id": "17628888",
  "sentences": [
    5,
    7
  ]
}
```
### Этап потери/восстановления свидетельства
Сопоставьте ранги исходных списков, вклад RRF, порядок cross-encoder, фактически переданные sentence IDs и валидацию ссылки в ответе. BM25-only generation не входит в план 180 вызовов ЛР3, поэтому отдельный ответ BM25 не придумывается.


## Переранжирование изменило ответ модели

**Claim 756 / gold=SUPPORT:** Many proteins in human cells can be post-translationally modified at lysine residues via acetylation.



### Полные исходные top-20 lists
**Dense**
1. doc_id=27134527 score=0.82990474
2. doc_id=17919731 score=0.81224704
3. doc_id=2831620 score=0.80136943
4. doc_id=8646760 score=0.78307939
5. doc_id=6669242 score=0.75489396
6. doc_id=12172346 score=0.73267347
7. doc_id=32638085 score=0.72653162
8. doc_id=36180468 score=0.72156751
9. doc_id=4361990 score=0.72068179
10. doc_id=16242975 score=0.72063500
11. doc_id=25901598 score=0.72056186
12. doc_id=1748921 score=0.71772194
13. doc_id=503050 score=0.71445328
14. doc_id=12217662 score=0.71284258
15. doc_id=17911973 score=0.70887446
16. doc_id=25515662 score=0.70830649
17. doc_id=984825 score=0.70618129
18. doc_id=22036571 score=0.70512164
19. doc_id=3052213 score=0.70432413
20. doc_id=7042304 score=0.70389426
**BM25**
1. doc_id=17919731 score=36.80328684
2. doc_id=27134527 score=31.89130869
3. doc_id=3230361 score=28.18000118
4. doc_id=175735 score=26.67379908
5. doc_id=8646760 score=23.43416335
6. doc_id=25606339 score=22.45948984
7. doc_id=12588500 score=21.69472777
8. doc_id=12172346 score=21.59266777
9. doc_id=25901598 score=21.06659764
10. doc_id=2831620 score=19.33851364
11. doc_id=3829232 score=18.58360893
12. doc_id=22036571 score=17.78122674
13. doc_id=12225214 score=16.96987286
14. doc_id=42267740 score=16.84341148
15. doc_id=40447899 score=16.12409901
16. doc_id=1243475 score=15.59114858
17. doc_id=1744752 score=15.48175403
18. doc_id=19099739 score=15.26778604
19. doc_id=17648235 score=15.18181482
20. doc_id=502591 score=14.98742098
**RRF с вкладами обоих методов**
1. doc_id=17919731 RRF=0.03252247 (Dense rank=2, +0.01612903; BM25 rank=1, +0.01639344)
2. doc_id=27134527 RRF=0.03252247 (Dense rank=1, +0.01639344; BM25 rank=2, +0.01612903)
3. doc_id=8646760 RRF=0.03100962 (Dense rank=4, +0.01562500; BM25 rank=5, +0.01538462)
4. doc_id=2831620 RRF=0.03015873 (Dense rank=3, +0.01587302; BM25 rank=10, +0.01428571)
5. doc_id=12172346 RRF=0.02985740 (Dense rank=6, +0.01515152; BM25 rank=8, +0.01470588)
6. doc_id=25901598 RRF=0.02857726 (Dense rank=11, +0.01408451; BM25 rank=9, +0.01449275)
7. doc_id=22036571 RRF=0.02670940 (Dense rank=18, +0.01282051; BM25 rank=12, +0.01388889)
8. doc_id=3230361 RRF=0.01587302 (Dense rank=None, +0.00000000; BM25 rank=3, +0.01587302)
9. doc_id=175735 RRF=0.01562500 (Dense rank=None, +0.00000000; BM25 rank=4, +0.01562500)
10. doc_id=6669242 RRF=0.01538462 (Dense rank=5, +0.01538462; BM25 rank=None, +0.00000000)
11. doc_id=25606339 RRF=0.01515152 (Dense rank=None, +0.00000000; BM25 rank=6, +0.01515152)
12. doc_id=12588500 RRF=0.01492537 (Dense rank=None, +0.00000000; BM25 rank=7, +0.01492537)
13. doc_id=32638085 RRF=0.01492537 (Dense rank=7, +0.01492537; BM25 rank=None, +0.00000000)
14. doc_id=36180468 RRF=0.01470588 (Dense rank=8, +0.01470588; BM25 rank=None, +0.00000000)
15. doc_id=4361990 RRF=0.01449275 (Dense rank=9, +0.01449275; BM25 rank=None, +0.00000000)
16. doc_id=16242975 RRF=0.01428571 (Dense rank=10, +0.01428571; BM25 rank=None, +0.00000000)
17. doc_id=3829232 RRF=0.01408451 (Dense rank=None, +0.00000000; BM25 rank=11, +0.01408451)
18. doc_id=1748921 RRF=0.01388889 (Dense rank=12, +0.01388889; BM25 rank=None, +0.00000000)
19. doc_id=503050 RRF=0.01369863 (Dense rank=13, +0.01369863; BM25 rank=None, +0.00000000)
20. doc_id=12225214 RRF=0.01369863 (Dense rank=None, +0.00000000; BM25 rank=13, +0.01369863)
**RRF + cross-encoder**
1. doc_id=27134527 CE=5.986681; RRF=0.03252247 (Dense rank=1; BM25 rank=2)
2. doc_id=17919731 CE=5.550571; RRF=0.03252247 (Dense rank=2; BM25 rank=1)
3. doc_id=25901598 CE=3.209073; RRF=0.02857726 (Dense rank=11; BM25 rank=9)
4. doc_id=2831620 CE=2.965200; RRF=0.03015873 (Dense rank=3; BM25 rank=10)
5. doc_id=8646760 CE=2.961894; RRF=0.03100962 (Dense rank=4; BM25 rank=5)
6. doc_id=22036571 CE=1.316138; RRF=0.02670940 (Dense rank=18; BM25 rank=12)
7. doc_id=175735 CE=0.727707; RRF=0.01562500 (Dense rank=None; BM25 rank=4)
8. doc_id=12172346 CE=0.405159; RRF=0.02985740 (Dense rank=6; BM25 rank=8)
9. doc_id=25606339 CE=-0.572547; RRF=0.01515152 (Dense rank=None; BM25 rank=6)
10. doc_id=3230361 CE=-1.033794; RRF=0.01587302 (Dense rank=None; BM25 rank=3)
11. doc_id=6669242 CE=-1.590796; RRF=0.01538462 (Dense rank=5; BM25 rank=None)
12. doc_id=16242975 CE=-1.924894; RRF=0.01428571 (Dense rank=10; BM25 rank=None)
13. doc_id=1748921 CE=-2.435867; RRF=0.01388889 (Dense rank=12; BM25 rank=None)
14. doc_id=12588500 CE=-2.629358; RRF=0.01492537 (Dense rank=None; BM25 rank=7)
15. doc_id=32638085 CE=-3.502239; RRF=0.01492537 (Dense rank=7; BM25 rank=None)
16. doc_id=36180468 CE=-3.649599; RRF=0.01470588 (Dense rank=8; BM25 rank=None)
17. doc_id=12225214 CE=-3.704811; RRF=0.01369863 (Dense rank=None; BM25 rank=13)
18. doc_id=4361990 CE=-4.246636; RRF=0.01449275 (Dense rank=9; BM25 rank=None)
19. doc_id=503050 CE=-4.293361; RRF=0.01369863 (Dense rank=13; BM25 rank=None)
20. doc_id=3829232 CE=-4.983001; RRF=0.01408451 (Dense rank=None; BM25 rank=11)
### Эталонное обоснование (doc_id и sentence IDs из разметки)
DOC 2831620 / SUPPORT: sentence IDs [0]
### Переданные предложения (top-3 после сборки бюджета 2048)
**Dense**
```text
DOC 27134527 — The growing landscape of lysine acetylation links metabolism and cell signalling
[0] Lysine acetylation is a conserved protein post-translational modification that links acetyl-coenzyme A metabolism and cellular signalling.
[1] Recent advances in the identification and quantification of lysine acetylation by mass spectrometry have increased our understanding of lysine acetylation, implicating it in many biological processes through the regulation of protein interactions, activity and localization.
[2] In addition, proteins are frequently modified by other types of acylations, such as formylation, butyrylation, propionylation, succinylation, malonylation, myristoylation, glutarylation and crotonylation.
[3] The intricate link between lysine acylation and cellular metabolism has been clarified by the occurrence of several such metabolite-sensitive acylations and their selective removal by sirtuin deacylases.
[4] These emerging findings point to new functions for different lysine acylations and deacylating enzymes and also highlight the mechanisms by which acetylation regulates various cellular processes.
DOC 17919731 — BRIEFINGS IN FUNCTIONAL GENOMICS AND PROTEOMICS. VOL 5. NO 3. 209^221 doi:10.1093/bfgp/ell028 Histone acetylation in gene regulation
[0] Genetic information is packaged in the highly dynamic nucleoprotein structure called chromatin.
[1] Many biological processes are regulated via post-translational modifications of key proteins.
[2] Acetylation of lysine residues at the N-terminal histone tails is one of the most studied covalent modifications influencing gene regulation in eukaryotic cells.
[3] This review focuses on the role of enzymes involved in controlling both histone and non-histone proteins acetylation levels in the cell, with particular emphasis on their effects on cancer.
DOC 2831620 — Protein Lysine Acetylated/Deacetylated Enzymes and the Metabolism-Related Diseases
[0] Lysine acetylation is a reversible posttranslational modifcation, an epigenetic phenomenon, referred to as transfer of an acetyl group from acetyl CoA to lysine e- amino group of targeted protein, which is modulated by acetyltransferases (histone/ lysine (K) acetyltransferases, HATs/KATs) and deacetylases (histone/lysine (K) deacetylases, HDACs/KDACs).
[1] Lysine acetylation regulates various metabolic processes, such as fatty acid oxidation, Krebs cycle, oxidative phosphorylation, angiogenesis and so on.
[2] Thus disorders of lysine acetylation may be correlated with obesity, diabetes and cardiovascular disease, which are termed as the metabolic complication.
[3] With accumulating studies on proteomic acetylation, lysine acetylation also involves in cell immune status and degenerative diseases, for example, Alzheimer’s disease and Huntington’s disease.
[4] This review primarily summarizes the current studies of lysine acetylation in metabolism modulation and in metabolism-related diseases, such as cardiovascular disease and fat metabolism disorder.
```
**BM25**
```text
DOC 17919731 — BRIEFINGS IN FUNCTIONAL GENOMICS AND PROTEOMICS. VOL 5. NO 3. 209^221 doi:10.1093/bfgp/ell028 Histone acetylation in gene regulation
[0] Genetic information is packaged in the highly dynamic nucleoprotein structure called chromatin.
[1] Many biological processes are regulated via post-translational modifications of key proteins.
[2] Acetylation of lysine residues at the N-terminal histone tails is one of the most studied covalent modifications influencing gene regulation in eukaryotic cells.
[3] This review focuses on the role of enzymes involved in controlling both histone and non-histone proteins acetylation levels in the cell, with particular emphasis on their effects on cancer.
DOC 27134527 — The growing landscape of lysine acetylation links metabolism and cell signalling
[0] Lysine acetylation is a conserved protein post-translational modification that links acetyl-coenzyme A metabolism and cellular signalling.
[1] Recent advances in the identification and quantification of lysine acetylation by mass spectrometry have increased our understanding of lysine acetylation, implicating it in many biological processes through the regulation of protein interactions, activity and localization.
[2] In addition, proteins are frequently modified by other types of acylations, such as formylation, butyrylation, propionylation, succinylation, malonylation, myristoylation, glutarylation and crotonylation.
[3] The intricate link between lysine acylation and cellular metabolism has been clarified by the occurrence of several such metabolite-sensitive acylations and their selective removal by sirtuin deacylases.
[4] These emerging findings point to new functions for different lysine acylations and deacylating enzymes and also highlight the mechanisms by which acetylation regulates various cellular processes.
DOC 3230361 — Generation and characterization of methyl-lysine histone antibodies.
[0] Publisher Summary This chapter summarizes the development and characterization of rabbit polyclonal antibodies named histone that are directed against the methylated H3-K9 position.
[1] It provides protocols for peptide design, rabbit immunizations, and quality controls of methyl-lysine histone antibodies, followed by their in vivo characterization using indirect IF of inter-and metaphase chromatin in wild-type (wt) and mutant mouse cells that are deficient for the Suv39h histone methyltransferases (HMTases).
[2] Histone amino-termini (tails) protrude from the nucleosome core and are subject to a variety of post-translational modifications, including acetylation (on lysine residues), phosphorylation (on serine and threonine residues), methylation (on lysine and arginine residues), ubiquitination (on lysine residues), and ADP-ribosylation (on glutamic acid residues).
[3] In addition to their structural roles, histones play important functions in the control of gene expression by regulating access to the underlying nucleosomal template.
[4] It is without doubt that the development of high-quality, position-specific methyl-lysine histone antibodies can provide important tools for the further decoding of the epigenetic information, which is in part, indexed by distinct methylation states of selective lysine residues in the histone amino-termini.
[5] A comparative analysis indicates significant discrepancies in the specificity and avidity of the available methyl-lysine histone antibodies and highlights the need for extensive quality controls, such that experimental data can be correctly interpreted despite the exquisite complexity of histone lysine methylation.
```
**RRF**
```text
DOC 17919731 — BRIEFINGS IN FUNCTIONAL GENOMICS AND PROTEOMICS. VOL 5. NO 3. 209^221 doi:10.1093/bfgp/ell028 Histone acetylation in gene regulation
[0] Genetic information is packaged in the highly dynamic nucleoprotein structure called chromatin.
[1] Many biological processes are regulated via post-translational modifications of key proteins.
[2] Acetylation of lysine residues at the N-terminal histone tails is one of the most studied covalent modifications influencing gene regulation in eukaryotic cells.
[3] This review focuses on the role of enzymes involved in controlling both histone and non-histone proteins acetylation levels in the cell, with particular emphasis on their effects on cancer.
DOC 27134527 — The growing landscape of lysine acetylation links metabolism and cell signalling
[0] Lysine acetylation is a conserved protein post-translational modification that links acetyl-coenzyme A metabolism and cellular signalling.
[1] Recent advances in the identification and quantification of lysine acetylation by mass spectrometry have increased our understanding of lysine acetylation, implicating it in many biological processes through the regulation of protein interactions, activity and localization.
[2] In addition, proteins are frequently modified by other types of acylations, such as formylation, butyrylation, propionylation, succinylation, malonylation, myristoylation, glutarylation and crotonylation.
[3] The intricate link between lysine acylation and cellular metabolism has been clarified by the occurrence of several such metabolite-sensitive acylations and their selective removal by sirtuin deacylases.
[4] These emerging findings point to new functions for different lysine acylations and deacylating enzymes and also highlight the mechanisms by which acetylation regulates various cellular processes.
DOC 8646760 — Identification and Functional Characterization of N-Terminally Acetylated Proteins in Drosophila melanogaster
[0] Protein modifications play a major role for most biological processes in living organisms.
[1] Amino-terminal acetylation of proteins is a common modification found throughout the tree of life: the N-terminus of a nascent polypeptide chain becomes co-translationally acetylated, often after the removal of the initiating methionine residue.
[2] While the enzymes and protein complexes involved in these processes have been extensively studied, only little is known about the biological function of such N-terminal modification events.
[3] To identify common principles of N-terminal acetylation, we analyzed the amino-terminal peptides from proteins extracted from Drosophila Kc167 cells.
[4] We detected more than 1,200 mature protein N-termini and could show that N-terminal acetylation occurs in insects with a similar frequency as in humans.
[5] As the sole true determinant for N-terminal acetylation we could extract the (X)PX rule that indicates the prevention of acetylation under all circumstances.
[6] We could show that this rule can be used to genetically engineer a protein to study the biological relevance of the presence or absence of an acetyl group, thereby generating a generic assay to probe the functional importance of N-terminal acetylation.
[7] We applied the assay by expressing mutated proteins as transgenes in cell lines and in flies.
[8] Here, we present a straightforward strategy to systematically study the functional relevance of N-terminal acetylations in cells and whole organisms.
[9] Since the (X)PX rule seems to be of general validity in lower as well as higher eukaryotes, we propose that it can be used to study the function of N-terminal acetylation in all species.
```
**RRF + CE**
```text
DOC 27134527 — The growing landscape of lysine acetylation links metabolism and cell signalling
[0] Lysine acetylation is a conserved protein post-translational modification that links acetyl-coenzyme A metabolism and cellular signalling.
[1] Recent advances in the identification and quantification of lysine acetylation by mass spectrometry have increased our understanding of lysine acetylation, implicating it in many biological processes through the regulation of protein interactions, activity and localization.
[2] In addition, proteins are frequently modified by other types of acylations, such as formylation, butyrylation, propionylation, succinylation, malonylation, myristoylation, glutarylation and crotonylation.
[3] The intricate link between lysine acylation and cellular metabolism has been clarified by the occurrence of several such metabolite-sensitive acylations and their selective removal by sirtuin deacylases.
[4] These emerging findings point to new functions for different lysine acylations and deacylating enzymes and also highlight the mechanisms by which acetylation regulates various cellular processes.
DOC 17919731 — BRIEFINGS IN FUNCTIONAL GENOMICS AND PROTEOMICS. VOL 5. NO 3. 209^221 doi:10.1093/bfgp/ell028 Histone acetylation in gene regulation
[0] Genetic information is packaged in the highly dynamic nucleoprotein structure called chromatin.
[1] Many biological processes are regulated via post-translational modifications of key proteins.
[2] Acetylation of lysine residues at the N-terminal histone tails is one of the most studied covalent modifications influencing gene regulation in eukaryotic cells.
[3] This review focuses on the role of enzymes involved in controlling both histone and non-histone proteins acetylation levels in the cell, with particular emphasis on their effects on cancer.
DOC 25901598 — An acetylation switch in p53 mediates holo-TFIID recruitment.
[0] Posttranslational modifications mediate important regulatory functions in biology.
[1] The acetylation of the p53 transcription factor, for example, promotes transcriptional activation of target genes including p21.
[2] Here we show that the acetylation of two lysine residues in p53 promotes recruitment of the TFIID subunit TAF1 to the p21 promoter through its bromodomains.
[3] UV irradiation of cells diacetylates p53 at lysines 373 and 382, which in turn recruits TAF1 to a distal p53-binding site on the p21 promoter prior to looping to the core promoter.
[4] Disruption of acetyl-p53/bromodomain interaction inhibits TAF1 recruitment to both the distal p53-binding site and the core promoter.
[5] Further, the TFIID subunits TAF4, TAF5, and TBP are detected on the core promoter prior to TAF1, suggesting that, upon DNA damage, distinct subunits of TFIID may be recruited separately to the p21 promoter and that the transcriptional activation depends on posttranslational modification of the p53 transcription factor.
```
### Ответы модели
**Dense**
status=completed, parse=valid, predicted=SUPPORT, correct_label=True, correct_citation=False

```json
{
  "label": "SUPPORT",
  "doc_id": "27134527",
  "sentences": [
    0,
    1,
    4
  ]
}
```
**RRF**
status=completed, parse=valid, predicted=SUPPORT, correct_label=True, correct_citation=False

```json
{
  "label": "SUPPORT",
  "doc_id": "27134527",
  "sentences": [
    0
  ]
}
```
**RRF + CE**
status=completed, parse=valid, predicted=SUPPORT, correct_label=True, correct_citation=False

```json
{
  "label": "SUPPORT",
  "doc_id": "27134527",
  "sentences": [
    0,
    1,
    4
  ]
}
```
### Этап потери/восстановления свидетельства
Сопоставьте ранги исходных списков, вклад RRF, порядок cross-encoder, фактически переданные sentence IDs и валидацию ссылки в ответе. BM25-only generation не входит в план 180 вызовов ЛР3, поэтому отдельный ответ BM25 не придумывается.
