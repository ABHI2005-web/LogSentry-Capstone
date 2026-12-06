
import csv
from itertools import islice
from pathlib import Path
from tkinter import Tk, filedialog

root = Tk()
root.withdraw()

source = filedialog.askopenfilename(
    title="Select original Event_traces.csv",
    filetypes=[("CSV files", "*.csv")]
)

root.destroy()

if source:
    output = Path(__file__).parent / "test_2000_blocks.csv"

    with open(source, "r", encoding="utf-8-sig", newline="") as infile:
        with open(output, "w", encoding="utf-8", newline="") as outfile:
            reader = csv.reader(infile)
            writer = csv.writer(outfile)

            writer.writerows(islice(reader, 2001))

    print("Dataset created successfully!")
    print("Saved at:", output)
else:
    print("No file selected.")
