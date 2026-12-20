# progressbar95-save-file-decoder
A simple python script to decrypt PB95 save files into readable JSON and vice versa.
Credit to [J](https://steamcommunity.com/sharedfiles/filedetails/?id=3808069883) for figuring out the decryption key needed and writing the initial decryption. I have gone ahead and cleaned it up, added re-encryption to it, and included automatic JSON pretty-printing.

## Requirements
- Python 3.10 or newer

## Usage
Simply run the included python file in the same directory as your save file:
- `<command> <source file>`
- e.g. `de savedata.txt`

Optionally, specify an output filename:
- `<command> <source file> <output file>`
- e.g. `en mysave.json savedata_new.txt`

This table lists the available commands
|Command|Function|
|-------|--------|
|en|Encrypts a given file to make it compatible with PB95|
|de|Decrypts a given file into readable JSON|
