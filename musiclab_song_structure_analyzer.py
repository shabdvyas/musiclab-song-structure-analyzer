"""Song structure: sections, timing, energy, form."""

def analyse(sections, bpm, beats_per_bar=4):
    """sections: list of (name, bars, energy 1-10)."""
    bar_seconds = beats_per_bar * 60 / bpm
    rows, t = [], 0.0
    for name, bars, energy in sections:
        dur = bars * bar_seconds
        rows.append({"name": name, "bars": bars, "energy": energy,
                     "start": t, "duration": dur})
        t += dur
    return rows, t

def form_label(sections):
    labels, out = {}, []
    for name, _, _ in sections:
        key = name.rstrip(" 0123456789")
        if key not in labels:
            labels[key] = chr(ord("A") + len(labels))
        out.append(labels[key])
    return "".join(out)

def mmss(seconds):
    return f"{int(seconds//60)}:{int(seconds%60):02d}"

if __name__ == "__main__":
    song = [("Intro",4,3),("Verse",8,5),("Pre-Chorus",4,7),("Chorus",8,10),
            ("Verse",8,5),("Pre-Chorus",4,7),("Chorus",8,10),
            ("Bridge",8,6),("Chorus",8,10),("Outro",4,4)]
    rows, total = analyse(song, bpm=122)
    for r in rows:
        bar = "#" * r["energy"]
        print(f"{mmss(r['start'])}  {r['name']:<11} {r['bars']:>2} bars "
              f"({r['duration']:.0f}s)  energy {r['energy']:>2} {bar}")
    avg_e = sum(r["energy"] * r["duration"] for r in rows) / total
    peak = max(rows, key=lambda r: r["energy"])
    print(f"\nTotal {mmss(total)}, form {form_label(song)}, "
          f"weighted energy {avg_e:.1f}/10, first peak at {mmss(peak['start'])} ({peak['name']})")
    chorus_share = sum(r["duration"] for r in rows if r["name"] == "Chorus") / total
    print(f"Chorus share of song: {chorus_share:.0%}")
