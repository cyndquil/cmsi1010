"""Draw Person-style ancestry as SVG. Uses only Python's standard library."""
from html import escape
from pathlib import Path


def family_depth(person, active=None):
    """Count levels, including the starting person. Reject ancestry cycles."""
    if person is None:
        return 0
    active = set() if active is None else active
    if id(person) in active:
        raise ValueError("A person cannot be their own ancestor")
    branch = active | {id(person)}
    return 1 + max(family_depth(person.mom, branch),
                   family_depth(person.dad, branch))


def graphical_family_tree(person, filename="family_tree.svg"):
    """Accept a Person and write a graphical tree of all known ancestors.

    Children appear on the left and their parents on the right.
    Return the output path. Unknown parents are omitted.
    """
    if person is None:
        raise ValueError("A starting person is required")
    depth = family_depth(person)
    nodes, edges = [], []
    next_row = 0
    box_w, box_h, column_gap, row_gap, margin = 250, 66, 70, 100, 30

    def visit(current, level):
        nonlocal next_row
        parents = []
        for relation, parent in (("mom", current.mom), ("dad", current.dad)):
            if parent is not None:
                parents.append((relation, visit(parent, level + 1)))
        if parents:
            y = sum(position[1] for _, position in parents) / len(parents)
        else:
            y = margin + 100 + next_row * row_gap
            next_row += 1
        x = margin + level * (box_w + column_gap)
        for relation, (px, py) in parents:
            edges.append((x + box_w, y, px, py, relation))
        nodes.append((x, y, current))
        return x, y

    visit(person, 0)
    width = margin * 2 + depth * (box_w + column_gap)
    height = max(y for _, y, _ in nodes) + box_h + margin
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" '
           f'height="{height}" viewBox="0 0 {width} {height}">',
           '<defs><pattern id="dots" width="24" height="24" patternUnits="userSpaceOnUse"><circle cx="4" cy="4" r="1.5" fill="#f6cade"/></pattern><g id="kitty" stroke="#563b49" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M18 31 L16 8 L36 20 Q50 14 65 20 L84 8 L82 32 Q94 46 83 62 Q70 77 49 76 Q25 76 15 61 Q5 45 18 31Z" fill="white"/><ellipse cx="34" cy="46" rx="3" ry="4" fill="#563b49" stroke="none"/><ellipse cx="66" cy="46" rx="3" ry="4" fill="#563b49" stroke="none"/><ellipse cx="50" cy="54" rx="5" ry="3.5" fill="#ffd45e" stroke-width="1.5"/><path d="M10 43 L1 40 M11 51 L1 52 M15 59 L5 64 M89 43 L99 40 M89 51 L99 52 M85 59 L95 64"/><path d="M68 18 Q56 4 53 18 Q50 29 66 28 Q77 40 84 31 Q91 20 76 17Z" fill="#f58cbb" stroke="#c94e88"/><circle cx="70" cy="23" r="6" fill="#ffadd1" stroke="#c94e88"/></g></defs>',
           '<rect width="100%" height="100%" fill="#fff0f6"/>',
           '<rect width="100%" height="100%" fill="url(#dots)"/>',
           '<g font-family="Trebuchet MS, Arial, sans-serif">',
           '<text x="30" y="35" font-size="28" font-weight="bold" fill="#a83265">Our family tree &#9829;</text>',
           f'<text x="30" y="65" font-size="14" fill="#99456a">'
           '&#9829; &#9829; &#9829;</text>']
    svg.append(f'<use href="#kitty" transform="translate({width - 110},8) scale(0.75)"/>')
    for x, y, px, py, relation in edges:
        middle = (x + px) / 2
        svg.append(f'<path d="M{x},{y} H{middle} V{py} H{px}" '
                   'fill="none" stroke="#e69abb" stroke-width="3" stroke-linejoin="round"/>')
        svg.append(f'<text x="{px - 32}" y="{py - 6}" '
                   f'font-size="11" fill="#99456a">{relation}</text>')
    for x, y, current in nodes:
        name = escape(str(current.name))
        span = (escape(f"{current.born or '?'} - {current.died or '?'}")
                if current.born is not None or current.died is not None
                else '&#9829; &#9829; &#9829;')
        svg.extend([
            f'<rect x="{x}" y="{y - box_h / 2}" width="{box_w}" '
            f'height="{box_h}" rx="20" fill="#fffafd" stroke="#db78a3" stroke-width="2"/>',
            f'<use href="#kitty" transform="translate({x + 200},{y - 17}) scale(0.42)"/>',
            f'<text x="{x + 12}" y="{y - 5}" font-size="14" fill="#84214e" font-weight="bold" '
            f'textLength="180" lengthAdjust="spacingAndGlyphs">{name}</text>',
            f'<text x="{x + 12}" y="{y + 17}" font-size="12" '
            f'fill="#99456a">{span}</text>',
        ])
    svg.append('</g></svg>')
    path = Path(filename)
    path.write_text('\n'.join(svg), encoding='utf-8')
    return path
