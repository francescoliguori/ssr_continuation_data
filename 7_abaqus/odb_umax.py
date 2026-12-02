"""Largest nodal displacement in every frame of step SSR, for the plateau of collapse; run with
Abaqus python (2.7):  abaqus python odb_umax.py job [job ...]  ->  job.umax (frame time, max |u|)"""
import sys
from odbAccess import openOdb

for job in sys.argv[1:]:
    odb = openOdb(job + ".odb", readOnly=True)
    out = open(job + ".umax", "w")
    for fr in odb.steps["SSR"].frames:
        v = fr.fieldOutputs["U"].bulkDataBlocks
        m = 0.0
        for b in v:
            d = b.data
            for row in d:
                s = (row[0] ** 2 + row[1] ** 2) ** 0.5
                if s > m:
                    m = s
        out.write("%.8f %.6e\n" % (fr.frameValue, m))
    out.close()
    odb.close()
