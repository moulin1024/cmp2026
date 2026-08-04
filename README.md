# Springer Nature manuscript bundle

The manuscript is `inverse_flux.tex`. It uses the bundled Springer Nature
class `sn-jnl.cls`, bibliography database `references.bib`, and bibliography
style `sn-mathphys-num.bst`.

Compile from this directory with:

```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error inverse_flux.tex
```

The front matter contains the current author and affiliation. Funding and
author-contribution declarations remain placeholders and should be completed
before submission.

The current manuscript proves the estimate directly for a stationary
solution of the full stochastic Navier--Stokes equation. It does not
introduce a Galerkin dynamics or pass Galerkin invariant measures to a limit.
