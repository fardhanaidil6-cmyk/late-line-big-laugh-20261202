"""Late Line, Big Laugh entry: one line, 124 chars.

A straight-faced excuse for being late to work, two beats: the bus breaks
down (beat 1), the replacement bus gets a flat tyre (beat 2), and the punch
is the driver's look — as if the passengers planned it. Concrete objects
(bus, replacement bus, flat tyre, driver), no shrug, one read.
"""

import os

ENTRY = ("On my way to work the bus broke down, the replacement bus got a "
         "flat tyre, and the driver looked at us like we'd planned it.")

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
