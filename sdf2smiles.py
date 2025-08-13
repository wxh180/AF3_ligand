from rdkit import Chem
import sys
import os

def sdf_to_smiles(input_file, output_file=None):
    if not os.path.isfile(input_file):
        print(f"Error: File '{input_file}' not found.")
        return

    if output_file is None:
        output_file = os.path.splitext(input_file)[0] + '.smi'

    supplier = Chem.SDMolSupplier(input_file)
    with open(output_file, 'w') as f:
        for mol in supplier:
            if mol is not None:
                smiles = Chem.MolToSmiles(mol)
                name = mol.GetProp('_Name') if mol.HasProp('_Name') else 'NoName'
                f.write(f"{smiles}\t{name}\n")
    
    print(f"Converted {input_file} to {output_file}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python sdf_to_smiles.py input.sdf [output.smi]")
    else:
        input_sdf = sys.argv[1]
        output_smi = sys.argv[2] if len(sys.argv) > 2 else None
        sdf_to_smiles(input_sdf, output_smi)
