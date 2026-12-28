from pathlib import Path

TEXT = """\
"The Stop After the Last One", show no. 137, written for my person. 2 episodes, one a day.
1 ENGINE. Pim spots an unassigned stop at 2:17 a.m. An old woman boards with a… Chosen: Drive one stop further and let the water erase the depot schedule.
2 EMBER. …Behind him the depot's schedule runs like wet chalk; by the third stop the board is blank. At the stop after the last, the road simply becomes a pier. The old woman opens her jar and pours one black drop into the water. The flood falls to the gutter. On the bus, Pim's name hardens into a brass plate. She wipes the rain from the oldest route card inside her sleeve. It has his face and the date 1954. 'I painted it every time the route reset,' she says, and holds out the jar. One drop is left. 'Your turn to wait, Pim.'
Next? A: Drink the last drop and remember every Pim before him. B: Turn the bus around and leave her waiting on the pier. (not chosen yet)
The Viewer: One black drop, and a card with his face dated 1954. 159 points."""

output_dir = Path("/output")
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))
