# Helper classes and file parsing functions used by the rest of the project.


class Package:
    """Represents a delivery package: id, priority, destination, and weight."""

    def __init__(self, package_id, priority, destination, weight_kg):
        self.package_id = package_id
        self.priority = priority
        self.destination = destination
        self.weight_kg = weight_kg

    def __repr__(self):
        return ("Package(" + self.package_id
                + ", priority=" + str(self.priority)
                + ", dest=" + self.destination
                + ", weight=" + str(self.weight_kg) + "kg)")


class Depot:
    """Holds metadata for a depot node: location, capacity, active flag."""

    def __init__(self, name, location="Unknown", capacity=100, active=True):
        self.name = name
        self.location = location
        self.capacity = capacity
        self.active = active

    def __repr__(self):
        status = "active" if self.active else "inactive"
        return ("Depot(" + self.name
                + ", location=" + self.location
                + ", capacity=" + str(self.capacity)
                + ", " + status + ")")


def parse_network_file(filepath):
    """Read the network file and return three lists: nodes, edges, packages.

    The file has three sections labelled NODES, EDGES, and PACKAGES.
    Blank lines are skipped. We track which section we're in with a variable
    and parse each line accordingly.
    """
    nodes = []
    edges = []
    packages = []
    current_section = None

    f = open(filepath, "r")
    try:
        for raw_line in f:
            line = raw_line.strip()

            # Skip blank lines
            if line == "":
                continue

            # Check for section headers
            if line == "NODES":
                current_section = "nodes"
                continue
            if line == "EDGES":
                current_section = "edges"
                continue
            if line == "PACKAGES":
                current_section = "packages"
                continue

            # Parse depending on which section we're in
            if current_section == "nodes":
                # Node names can be space-separated on one line
                for name in line.split():
                    nodes.append(name)

            elif current_section == "edges":
                parts = line.split()
                if len(parts) == 3:
                    source = parts[0]
                    destination = parts[1]
                    weight = int(parts[2])
                    edges.append((source, destination, weight))

            elif current_section == "packages":
                parts = line.split()
                if len(parts) == 4:
                    pkg_id = parts[0]
                    priority = int(parts[1])
                    destination = parts[2]
                    weight_kg = float(parts[3])
                    packages.append(Package(pkg_id, priority, destination, weight_kg))
    finally:
        f.close()

    return nodes, edges, packages
