class Port():
    def parse_ports(s):
        ports = set()
        for part in s.split(","):
            part = part.strip()
            if "-" in part:
                a, b = part.split("-")
                ports.update(range(int(a), int(b) + 1))
            else:
                ports.add(int(part))
        return sorted(ports)
            