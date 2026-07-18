import json

from rdkit import Chem

m = Chem.MolFromSmiles('Cc1ccccc1')
atoms = m.GetAtoms()

for atom in atoms:
    print(atom.GetBonds())