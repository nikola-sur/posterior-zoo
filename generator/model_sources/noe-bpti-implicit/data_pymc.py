"""Original Noé et al. BPTI input; requires OpenMM 8.6.1, NumPy.
Fetch the CC BY 4.0 source archive, verify bytes, and read its PDB only.
AMBER99SB-ILDN + OBC, 1 nm nonperiodic cutoff, 300 K, no bond constraints.
"""
import hashlib, io, zipfile
from urllib.request import urlopen
import numpy as np
import openmm as mm
from openmm import app, unit

with urlopen("https://zenodo.org/api/records/3242635/files/code_notebooks.zip/content", timeout=60) as response:
    raw = response.read()
if hashlib.sha256(raw).hexdigest() != "3f0bd261ea416418a353cef5b3bbbb0462233975e080a46a5fd15c6f7d7621fa":
    raise ValueError("BPTI source archive changed")
pdb = app.PDBFile(io.StringIO(zipfile.ZipFile(io.BytesIO(raw)).read("notebooks/bpti/bpti.pdb").decode()))
SYSTEM = app.ForceField("amber99sbildn.xml", "amber99_obc.xml").createSystem(
    pdb.topology, nonbondedMethod=app.CutoffNonPeriodic,
    nonbondedCutoff=1*unit.nanometer, constraints=None, rigidWater=True)
CENTER = pdb.getPositions(asNumpy=True).value_in_unit(unit.nanometer)
CENTER = CENTER - CENTER[0]
assert CENTER.shape == (892, 3) and SYSTEM.getNumConstraints() == 0
SCALE = 0.02
KT = (unit.MOLAR_GAS_CONSTANT_R*300*unit.kelvin).value_in_unit(unit.kilojoule_per_mole)
