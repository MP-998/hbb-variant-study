from Bio.PDB import MMCIFParser

parser = MMCIFParser(QUIET=True)
structure = parser.get_structure("2HBS", "2HBS.cif")
model = structure[0]

print("Chains:", [chain.id for chain in model])

valine = model["H"][6]
phenylalanine = model["B"][85]

print("Chain H, residue 6:", valine.resname)
print("Chain B, residue 85:", phenylalanine.resname)

backbone = {"N", "CA", "C", "O"}

val_atoms = [atom for atom in valine if atom.name not in backbone]
phe_atoms = [atom for atom in phenylalanine if atom.name not in backbone]

print("Side-chain atoms:", len(val_atoms), len(phe_atoms))

from math import dist

distances = []
for val_atom in val_atoms:
    for phe_atom in phe_atoms:
        distance = dist(val_atom.coord, phe_atom.coord)
        distances.append((distance, val_atom.name, phe_atom.name))

minimum_distance, val_atom_name, phe_atom_name = min(distances)

print(f"Closest pair: H:Val6 {val_atom_name} and B:Phe85 {phe_atom_name}")
print(f"Minimum side-chain distance: {minimum_distance:.2f} angstroms")