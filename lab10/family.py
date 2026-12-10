class Person:
    def __init__(self, name, born=None, died=None, mom=None, dad=None):
        self.name = name
        self.born = born
        self.died = died
        self.mom = mom
        self.dad = dad

    def is_sibling_of(self, other):
        if other is None or self is other:
            return False

        same_mom = self.mom is not None and self.mom is other.mom
        same_dad = self.dad is not None and self.dad is other.dad
        return same_mom or same_dad

    def is_parent_of(self, other):
        """Return whether this person is a parent of the other person."""
        return other is not None and (
            other.mom is self or other.dad is self
        )

    def is_child_of(self, other):
        """Return whether this person is a child of the other person."""
        return other is not None and other.is_parent_of(self)

    def is_grandparent_of(self, other):
        """Return whether this person is a grandparent of the other person."""
        return other is not None and (
            self.is_parent_of(other.mom)
            or self.is_parent_of(other.dad)
        )

    def known_grandparents(self):
        """Return a list of zero to four known grandparent objects."""
        grandparents = []
        for parent in (self.mom, self.dad):
            if parent is not None:
                for grandparent in (parent.mom, parent.dad):
                    if grandparent is not None and grandparent not in grandparents:
                        grandparents.append(grandparent)
        return grandparents

    def life_span_text(self):
        """Return this person's birth and death years."""
        return f"{self.born or '?'}-{self.died or '?'}"

    def known_parent_count(self):
        """Return how many parents are recorded."""
        count = 0
        if self.mom is not None:
            count += 1
        if self.dad is not None:
            count += 1
        return count

    def is_aunt_or_uncle_of(self, other):
        """Return whether this person is a sibling of either parent."""
        return other is not None and (
            self.is_sibling_of(other.mom)
            or self.is_sibling_of(other.dad)
        )

    def __str__(self):
        span = f"({self.life_span_text()})"
        mom = self.mom.name if self.mom is not None else "?"
        dad = self.dad.name if self.dad is not None else "?"
        return f"{self.name} {span} mom: {mom}, dad: {dad}"

    def print_family_tree(self, prefix="", level=0):
        """Print the family tree starting from this person."""
        indent = "    " * level
        print(f"{prefix}{self.name} {self.life_span_text()}")

        if self.mom is not None:
            self.mom.print_family_tree(f"  {indent}mom: ", level + 1)

        if self.dad is not None:
            self.dad.print_family_tree(f"  {indent}dad: ", level + 1)


# Original family data
# Parents must be created before their children.

odi = Person("Odelie Copele", born="1824", died="1873")
paul = Person("Paul Grambois", born="1806")
eugenie = Person(
    "Eugénie Granbois",
    born="1838",
    died="1907",
    mom=odi,
    dad=paul,
)

charles = Person("Charles Granpere", born="1745", died="1809")
celeste = Person(
    "Céleste Lamelle",
    born="1814",
    died="1877",
    dad=charles,
)
joey_b = Person("Joey Baquié", born="1811", died="1882")
ferdinand = Person(
    "Ferdinand Baquié",
    born="1837",
    died="1883",
    mom=celeste,
    dad=joey_b,
)
louise = Person(
    "Louise Baquié",
    born="1868",
    died="1945",
    mom=eugenie,
    dad=ferdinand,
)

julie = Person("Julienne Montreuil", born="1796", died="1833")
agenor = Person("Agenor Ramos", born="1803", died="1846")
marie = Person(
    "Marie Ramos",
    born="1826",
    died="1904",
    mom=julie,
    dad=agenor,
)

marge = Person("Marguerite Cadeneth", born="1804", died="1870")
giacamo = Person("Giacamo Martino", born="1806", died="1852")
jacques = Person(
    "Jacques Martinez",
    born="1822",
    died="1891",
    mom=marge,
    dad=giacamo,
)
joseph = Person(
    "Joseph Martinez",
    born="1864",
    died="1926",
    mom=marie,
    dad=jacques,
)
adele = Person("Adele Martinez", mom=marie, dad=jacques)
mildred = Person(
    "Mildred Martinez",
    born="1911",
    died="1990",
    mom=louise,
    dad=joseph,
)

jeanne_c = Person("Jeanne Chauvin", born="1840", died="1866")
romain = Person("Romain Prévost", born="1832", died="1879")
jeanne_p = Person(
    "Jeanne Prévost",
    born="1864",
    mom=jeanne_c,
    dad=romain,
)

louise_a = Person("Louise Aubin", born="1814", died="1909")
pierre = Person("Pierre Fontaine", born="1818", died="1886")
ernie = Person(
    "Ernest Fontaine",
    born="1857",
    died="1919",
    mom=louise_a,
    dad=pierre,
)
suzanne = Person(
    "Suzanne Fontaine",
    born="1894",
    died="1979",
    mom=jeanne_p,
    dad=ernie,
)

vittoria = Person("Vittoria Trusiano", born="1813", died="1880")
francesco = Person("Francesco Alioto", born="c1813", died="c1880")
maria = Person(
    "Maria Alioto",
    born="1834",
    died=">1908",
    mom=vittoria,
    dad=francesco,
)

concetta = Person("Concetta Buccafusca", born="c1795", died="1843")
giuseppe = Person("Giuseppe Riggitano", born="c1786", died="1864")
santo = Person(
    "Santo Riggitano",
    born="1824",
    died="c1898",
    mom=concetta,
    dad=giuseppe,
)
salvatore = Person(
    "Salvatore Riggitano",
    born="1876",
    died="1960",
    mom=maria,
    dad=santo,
)
louis = Person(
    "Louis Prevost",
    born="1920",
    died="1997",
    mom=suzanne,
    dad=salvatore,
)
leo = Person("Robert Prevost", born="1955", mom=mildred, dad=louis)


# My family

maria_dominguez = Person("Maria Dominguez")
jose_guzman = Person("Jose Guzman")

maria_guzman = Person(
    "Maria Guzman",
    mom=maria_dominguez,
    dad=jose_guzman,
)

jose_chavez = Person("Jose Chavez")

cynthia = Person(
    "Cynthia Chavez",
    mom=maria_guzman,
    dad=jose_chavez,
)
jen = Person(
    "Jen Chavez",
    mom=maria_guzman,
    dad=jose_chavez,
)
alex = Person(
    "Alex Chavez",
    mom=maria_guzman,
    dad=jose_chavez,
)

# Joseph and Markus share our mother.
# Their fathers have not been entered.
joseph_sigler = Person("Joseph Sigler", mom=maria_guzman)
markus = Person("Markus Sigler", mom=maria_guzman)

amelia = Person("Amelia Larson", mom=cynthia)


# Display people from the original family.

print(marie)
print(agenor)
print(julie)
print(francesco)
print(vittoria)
print(louis)
print(adele)


# Check the original family's relationships.

print(adele.is_sibling_of(joseph))       # True
print(joseph.is_sibling_of(adele))       # True
print(salvatore.is_sibling_of(louise))   # False
print(marie.is_parent_of(adele))         # True
print(adele.is_child_of(marie))          # True
print(julie.is_grandparent_of(adele))    # True


# Separate parent objects with matching names.

p1 = Person(
    "Adele Martinez",
    mom=Person("Marie Ramos"),
    dad=Person("Jacques Martinez"),
)
p2 = Person(
    "Joseph Martinez",
    mom=Person("Marie Ramos"),
    dad=Person("Jacques Martinez"),
)
print(p1.is_sibling_of(p2))  # False


# Sharing the same parent objects.

p3 = Person("Marie Ramos")
p4 = Person("Jacques Martinez")
p1 = Person("Adele Martinez", mom=p3, dad=p4)
p2 = Person("Joseph Martinez", mom=p3, dad=p4)
print(p1.is_sibling_of(p2))  # True


# Try the new methods.

print(marie.life_span_text())             # 1826-1904
print(leo.known_parent_count())           # 2
print(adele.is_aunt_or_uncle_of(mildred))  # True


# Print the original family tree.

print()
print("Leo's family tree:")
leo.print_family_tree()


# Print my family's tree, starting with my daughter.

print()
print("Amelia's family tree:")
amelia.print_family_tree()


# Check my family's relationships.

print()
print("My family's relationship checks:")

print(cynthia.is_sibling_of(jen))                  # True
print(cynthia.is_sibling_of(alex))                 # True
print(cynthia.is_sibling_of(joseph_sigler))         # True
print(cynthia.is_sibling_of(markus))               # True

print(jose_chavez.is_parent_of(cynthia))           # True
print(jose_chavez.is_parent_of(jen))               # True
print(jose_chavez.is_parent_of(alex))              # True
print(jose_chavez.is_parent_of(joseph_sigler))     # False
print(jose_chavez.is_parent_of(markus))            # False

print(jose_guzman.is_grandparent_of(cynthia))      # True
print(maria_dominguez.is_grandparent_of(cynthia))  # True
print(cynthia.is_parent_of(amelia))                # True

print(jen.is_aunt_or_uncle_of(amelia))             # True
print(alex.is_aunt_or_uncle_of(amelia))            # True
print(joseph_sigler.is_aunt_or_uncle_of(amelia))    # True
print(markus.is_aunt_or_uncle_of(amelia))           # True

print(cynthia.known_parent_count())               # 2
print(amelia.known_parent_count())                # 1

from family_graph import graphical_family_tree

graphical_family_tree(amelia, "amelia_family_tree.svg")