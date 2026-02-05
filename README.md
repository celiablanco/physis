

# physis

Adapted from https://codeberg.org/egri-nagy/physis.

Digital organisms, self-replicating machine code programs evolving and metabolizing information. Development finished in 2003, codebase revived in 2025 October.

![Physis GUI showing lifespace as a grid](/doc/PhysisGUI.png)

Paper: Egri-Nagy, A., Nehaniv, C.L. (2003). Evolvability of the Genotype-Phenotype Relation in Populations of Self-Replicating Digital Organisms in a Tierra-Like System. In: Banzhaf, W., Ziegler, J., Christaller, T., Dittrich, P., Kim, J.T. (eds) Advances in Artificial Life. ECAL 2003. Lecture Notes in Computer Science(), vol 2801. Springer, Berlin, Heidelberg. https://doi.org/10.1007/978-3-540-39432-7_26 [Preprint](https://uhra.herts.ac.uk/id/eprint/2526/1/101997.pdf)

Old homepage: [physis.sf.net](https://physis.sourceforge.net/)

Usage:

to compile

```
ant
```

to generate documentation

```
ant doc
```
Running a simulation with or without GUI:
```
java physis.visualisation.PhysisGUI data/physis.props 
java physis.core.PHYSIS data/physis.props
```
The properties file needs to be edited to have the full path of the Physis folder. Java `CLASSPATH` also needs to be set properly.


technical TODO:
- replace the old build system (ant)
- revise the Java code to take care all the deprecations
- create a library that can be used more flexibly (e.g., from Clojure)
