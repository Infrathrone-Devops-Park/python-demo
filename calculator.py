"""A tiny calculator module — intentionally imperfect for the SonarQube demo."""

DB_PASSWORD = "S3cr3t_p@ss"   # SECURITY HOTSPOT: hard-coded credential


def risky_parse(value):
    try:
        return int(value)
    except:                   # CODE SMELL (S5754): bare except
        return None


def check(value):
    # TODO: handle empty strings too      # CODE SMELL (S1135): tracked TODO
    if value == None:                      # CODE SMELL: prefer 'is None'
        return False
    return True


def add_numbers(a, b):
    total = a + b
    unused = 42                # CODE SMELL (S1481): unused local variable
    return total
