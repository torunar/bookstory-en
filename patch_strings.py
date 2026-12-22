import csv
import struct

JP_EXE = "en/bin/BookStory_jp.exe"
EN_EXE = "en/bin/BookStory_en.exe"
CSV_FILE = "translation_strings.csv"
FORMS_CSV_FILE = "translation_forms.csv"
LAYOUT_CSV_FILE = "layout_patches.csv"
# MSVBVM50 trims spaces before the start of an empty field in Input #, so when the byte there
# happens to be a space, a saved Empty loads as Chr$(0) and later fails with "Type mismatch".
CODE_CSV_FILE = "code_patches.csv"

# VBReFormer left the original relocation table in the file but nothing uses it
# any more, so the translated strings are stored there.
AREA_VA = 0x5C8000
AREA_SIZE = 0x1EA00


def sections(exe):
	pe = struct.unpack_from("<I", exe, 0x3C)[0]
	count = struct.unpack_from("<H", exe, pe + 6)[0]
	table = pe + 24 + struct.unpack_from("<H", exe, pe + 20)[0]
	base = struct.unpack_from("<I", exe, pe + 52)[0]
	return [
		(base + va, raw, size)
		for _, va, size, raw in (
			struct.unpack_from("<IIII", exe, table + 40 * i + 8) for i in range(count)
		)
	]


def offset(exe, va):
	for start, raw, size in sections(exe):
		if start <= va < start + size:
			return raw + va - start
	raise ValueError(f"{va:#x} is outside the file")


def literal(exe, ref_va):
	target = offset(exe, struct.unpack_from("<I", exe, offset(exe, ref_va))[0])
	length = struct.unpack_from("<I", exe, target - 4)[0]
	return exe[target:target + length].decode("utf-16-le")


# Window labels use a Western font, where 円 shows as ‰~. Byte A5 shows as ¥ there,
# and in the game's Japanese code page that byte is the character U+FF65.
def game_text(text):
	return text.replace("¥", "\uff65")


def patch_forms(exe):
	with open(FORMS_CSV_FILE, encoding="utf-8", newline="") as f:
		rows = list(csv.DictReader(f))
	for row in rows:
		pos = int(row["OFFSET"], 16)
		size = len(row["JAPANESE"].encode("cp932"))
		text = game_text(row["ENGLISH"]).encode("cp932")
		if struct.unpack_from("<H", exe, pos - 2)[0] != size or exe[pos + size] != 0:
			raise SystemExit(f"{pos:#x}: no {size}-byte caption here")
		if len(text) > size:
			raise SystemExit(f"{pos:#x}: English text is longer than {size} bytes")
		exe[pos:pos + size] = text.ljust(size)
	return len(rows)


def patch_bytes(exe, csv_file):
	with open(csv_file, encoding="utf-8", newline="") as f:
		rows = list(csv.DictReader(f))
	for row in rows:
		pos = int(row["OFFSET"], 16)
		old, new = bytes.fromhex(row["OLD"]), bytes.fromhex(row["NEW"])
		if len(old) != len(new) or exe[pos:pos + len(old)] not in (old, new):
			raise SystemExit(f"{pos:#x}: unexpected data for {row['NOTE']}")
		exe[pos:pos + len(new)] = new
	return len(rows)


def main():
	jp = open(JP_EXE, "rb").read()
	en = bytearray(open(EN_EXE, "rb").read())
	area = offset(en, AREA_VA)
	data = bytearray()
	placed = {}

	with open(CSV_FILE, encoding="utf-8", newline="") as f:
		rows = list(csv.DictReader(f))

	for row in rows:
		ref = int(row["REFERENCE"], 16)
		if literal(jp, ref) != row["JAPANESE"]:
			raise SystemExit(f"{ref:#x}: Japanese text does not match {JP_EXE}")
		text = row["ENGLISH"]
		if text not in placed:
			raw = game_text(text).encode("utf-16-le")
			placed[text] = AREA_VA + len(data) + 4
			data += struct.pack("<I", len(raw)) + raw + b"\0\0"
			data += b"\0" * (-len(data) % 4)
		struct.pack_into("<I", en, offset(en, ref), placed[text])

	if len(data) > AREA_SIZE:
		raise SystemExit("translated strings do not fit")
	en[area:area + len(data)] = data
	forms = patch_forms(en)
	layout = patch_bytes(en, LAYOUT_CSV_FILE)
	code = patch_bytes(en, CODE_CSV_FILE)
	open(EN_EXE, "wb").write(en)
	print(f"{len(rows)} references patched, {len(data)} bytes of text, {forms} form captions, {layout} layout changes, {code} code changes")


if __name__ == "__main__":
	main()
