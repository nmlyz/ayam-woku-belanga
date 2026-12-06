import os

ENTRY = """Ayam Woku Belanga (Manado, serves 4)
Turmeric chicken simmered with lemongrass, makrut lime, kemangi (lemon basil): citrusy, peppery, green.

900g bone-in chicken thighs/drumsticks, skin off; 2 tbsp oil; paste blended: 8 shallots, 5 garlic cloves, 4 red bird's-eye chillies, 3cm turmeric, 2cm ginger, 4 candlenuts; 2 lemongrass stalks bruised; 6 makrut lime leaves torn; 1 tomato chopped; 300ml water; 1.5 tsp salt; 1 tsp sugar; 1/2 lime juiced; 40g kemangi leaves.

1. Fry paste in oil, medium heat, 5-6 min, stirring, till darker, oil beads at edges, raw smell gone.
2. Add chicken, lemongrass, lime leaves, tomato; high heat 3 min, till pieces coat yellow.
3. Add water, salt, sugar; cover, simmer low 25 min, turning halfway, till thickest piece is 74°C, juices clear.
4. Uncover, medium heat, reduce 3-5 min to glossy sauce coating a spoon, trailing clean across pan.
5. Off heat stir in lime juice, kemangi; cover 1 min till leaves wilt bright green; rest 5 min; spoon sauce over chicken."""


class GateError(RuntimeError):
    pass


def check_gate(text):
    if not text.strip():
        raise GateError("gate_empty: entry text is blank")
    if not 1 <= len(text) <= 1000:
        raise GateError(f"gate_length: {len(text)} chars, need 1..1000")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise GateError("gate_utf8: entry text is not valid UTF-8") from exc


def main():
    check_gate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(ENTRY.encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
