import re
import sys

path = sys.argv[1]
rom = open(path, "rb").read()
print("size:", hex(len(rom)))
for pat in [b"EEPROM", b"SRAM", b"FLASH", b"FLASH1M", b"Flash", b"Eeprom", b"SRAM_V", b"EEPROM_V"]:
    hits = [m.start() for m in re.finditer(pat, rom)]
    print(pat.decode(), len(hits), [hex(h) for h in hits[:12]])
for m in re.finditer(rb"[A-Z0-9_]{3,}_V\d{2,3}", rom):
    print("sig:", hex(m.start()), m.group().decode(errors="replace"))
for pat in [b"EEPROM", b"SRAM", b"FLASH"]:
    for m in re.finditer(pat, rom):
        s = max(0, m.start() - 16)
        print(pat.decode(), "ctx:", hex(m.start()), rom[s:m.start() + 48])

# GBA cartridge header
print("title:", rom[0xA0:0xAC])
print("code:", rom[0xAC:0xB0], "maker:", rom[0xB0:0xB2])
print("entry:", hex(int.from_bytes(rom[0:4], "little")))
print("logo ok:", rom[4:0xA0].hex()[:32])
print("checksum:", hex(rom[0xBD]))
# first instructions
print("first 64 bytes:", rom[:64].hex())
