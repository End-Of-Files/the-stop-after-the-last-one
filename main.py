from pathlib import Path

TEXT = """\
"The Stop After the Last One", show no. 137, written for my person. 3 episodes, one a day.
1 ENGINE. Pim spots an unassigned stop at 2:17 a.m. An old woman boards with a… Chosen: Drive one stop further and let the water erase the depot schedule.
2 EMBER. Pim drives past the last stop; the flood becomes a pier. The old woman… Chosen: Drink the last drop and remember every Pim before him.
3 ROCKET. …Then she grew up, kept the jar, and met every replacement at the last stop. The woman unclasps the brass plate from the bus and lays it in his palm. 'The first Pim was me,' she says. 'I painted a new one every time I came back.' Her thumb presses a small silver stamp into his hand. The plate reads PIM XII. 'Now,' she says, 'stamp somebody else.'
Next? A: Put the first Pim's name on the newest bus and drive her home. B: Pocket the stamp and let the last bus leave without a dispatcher. (not chosen yet)
The Viewer: The plate reads PIM XII, and the stamp is still warm in his palm. 224 points."""

output_dir = Path("/output")
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))
