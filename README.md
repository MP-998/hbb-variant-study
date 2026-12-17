# Structural Analysis of the HBB Glu7Val Variant

I used ClinVar and the experimental structure 2HBS to locate the
HBB Glu7Val substitution and explore how it contributes to contacts
between deoxyhemoglobin S molecules.

## From ClinVar to the structure

ClinVar lists the variant as `NM_000518.5:c.20A>T (p.Glu7Val)`.
I found the corresponding valine at position 6 in chain B of `2HBS`.
ClinVar counts the initial methionine, while the mature beta chain
starts at the next residue.

![Val6 in chain B of the 2HBS structure](val6-chain-b.png)

## Exploring the contact

In Mol*, I focused on Val6 in chain H and identified Phe85 in chain B.
The paper associated with `2HBS` describes how the mutant valine
contacts a pocket on another hemoglobin molecule. Phe85 is one of
the residues that form this pocket. This contact helps explain how
deoxyhemoglobin S molecules associate.

![Phe85 in chain B, a residue of the pocket that contacts Val6](phe85-chain-b.png)

## Measuring the contact with Python

I used Biopython to read the `2HBS.cif` structure and compared
all 21 pairs of side-chain atoms between Val6 in chain H and
Phe85 in chain B. The closest pair was **Val6 CG2 and Phe85 CE1**,
at **3.95 Å** in this structure.

To repeat the measurement, download `2HBS.cif` from RCSB PDB and
place it next to `measure_contact.py`. From that folder, run:

```bash
python -m pip install biopython==1.89
python measure_contact.py
```

## Sources

- [ClinVar variant record](https://www.ncbi.nlm.nih.gov/clinvar/variation/VCV000015333.7/)
- [RCSB PDB structure 2HBS](https://www.rcsb.org/structure/2HBS)
- [Harrington et al., 1997](https://doi.org/10.1006/jmbi.1997.1253)
- [Structural description of the pocket](https://doi.org/10.1021/acs.jpcb.4c03805)