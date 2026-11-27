#!/usr/bin/env python3
import os
EXCUSE = "I can't come in today — my AI agent negotiated a better salary with the toaster and I'm waiting for the counter-offer."
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f: f.write(EXCUSE)
if __name__ == "__main__": main()
