"""Convert Markdown V&V starter templates in templates/ to formatted .docx files."""

from __future__ import annotations

from pathlib import Path
from docx import Document


def md_to_docx(md_path: Path, out_path: Path) -> None:
    doc = Document()
    lines = md_path.read_text(encoding="utf-8").splitlines()
    table_buf: list[list[str]] = []

    def flush_table() -> None:
        if not table_buf:
            return
        rows = [r for r in table_buf if not all(set(c.strip()) <= set("-: ") for c in r)]
        if rows:
            cols = max(len(r) for r in rows)
            tbl = doc.add_table(rows=len(rows), cols=cols)
            tbl.style = "Light List Accent 1"
            for r_idx, row in enumerate(rows):
                for c_idx in range(cols):
                    tbl.rows[r_idx].cells[c_idx].text = row[c_idx].strip() if c_idx < len(row) else ""
        table_buf.clear()

    for line in lines:
        s = line.strip()
        if s.startswith("|") and s.endswith("|"):
            table_buf.append([c for c in s.strip("|").split("|")])
            continue
        flush_table()
        if not s or s == "---":
            continue
        if s.startswith("# "):
            doc.add_heading(s[2:].strip(), level=1)
        elif s.startswith("## "):
            doc.add_heading(s[3:].strip(), level=2)
        elif s.startswith("- "):
            doc.add_paragraph(s[2:].strip().replace("**", ""), style="List Bullet")
        elif s[:2].isdigit() and s[1:3] == ". ":
            doc.add_paragraph(s[3:].strip(), style="List Number")
        else:
            doc.add_paragraph(s.replace("`", "").replace("**", ""))

    flush_table()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(out_path)


def main() -> None:
    root = Path(__file__).resolve().parent
    tpl_dir = root / "templates"
    out_dir = root / "outputs"
    for md in sorted(tpl_dir.glob("*.md")):
        dest = out_dir / md.with_suffix(".docx").name
        md_to_docx(md, dest)
        print(f"Generated {dest.name}")


if __name__ == "__main__":
    main()
