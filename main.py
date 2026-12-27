from pathlib import Path

TEXT = "\n".join([
    "\"The Stop After the Last One\", show no. 137, written for my person. 1 episode, one a day.",
    "1 ENGINE. At 2:17 a.m. Pim sees one name left on the manifest that belongs to no route: the stop after the last one. He announces it anyway. An old woman boards with a jar of rain from a town that flooded years ago. She asks to be let out after the final stop. As Pim pulls past the depot he sees every bus parked with its lights on, and his name painted on the side of the newest bus. The rulebook says a dispatcher never drives. The woman unscrews the jar. Water starts to gather at the curbs.",
    "Next? A: Drive one stop further and let the water erase the depot schedule. B: Stop the bus and pour the jar out at the depot gate. (not chosen yet)",
    "The Viewer: Water is gathering at the curbs, and the rulebook is still on the dashboard. 68 points.",
])

output_dir = Path("/output")
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))
