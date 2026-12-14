# Provenance and credit

[Excession](https://exsn.org) is the credited author of the paper and repository. The [citation file](../CITATION.cff) gives the preferred form of citation. The [MIT license](../LICENSE) names Excession as copyright holder.

## Mathematical sources

Human-directed research with AI tools supplied the initial arguments and the integer data.

- **Five colors.** Earlier work supplied the star palette argument, triangle estimates and degree selection. An incorrect elimination step in the earlier proof of the coefficient 13/50 required a [replacement estimate](AUDIT_REPORT.md). The current proof does not use the earlier quartic.
- **Six colors.** The source material supplied the sector inequalities, the common-neighborhood estimates and a certificate from a numerical search. The [integer certificate](../verification/certificate.json) is unchanged. Its SHA-256 digest is `7c7f937737cad4f0c40d50c7a0b265efdd3ba93c8da1e9aef9846fb95b6188ae`. The verification programs check the supplied data without repeating the optimization.
- **Appendices.** The switching and harmonic-vector arguments derive from the same research project. The paper states their hypotheses separately and does not use them to obtain the unrestricted bounds.

## Use of AI tools

The human project lead set the research questions, directed review and selected the scope of the publication. ChatGPT (OpenAI) reconstructed the arguments, identified the error in the five-color proof, derived the residual estimate in Lemma 4.1, checked public sources and wrote the manuscript, audit and Python programs. It compared the finite calculations with earlier implementations and checked the typeset paper. The earlier arguments and programs were available during this work. These checks do not constitute an independent review.

## Attribution limits

The [public discussion of 11 December 2026](https://github.com/1337isnot1337/solved-conjectures/issues/1387) gives the binary rectangle identity and dimension count in Lemma 5.1. The available records do not establish that the project's version was independent. See [prior work](PRIOR_WORK.md).

An earlier five-color account refers to an external report on a weaker bound. The report was unavailable for this audit. Its authorship, contents and influence on the earlier work remain uncertain. No proof in this paper invokes the reported bound.
