from lo_trinh import Route


def test_lo_trinh_rong():
    route = Route()
    route.insert(0, "A")
    assert route.stops() == ["A"]
    assert len(route) == 1
    assert route.moves == 0


def test_chen_khi_day():
    route = Route()
    for stop in ("A", "B"):
        route.append(stop)

    assert route._capacity == 2
    assert route._size == 2

    route.insert(1, "X")

    assert route.stops() == ["A", "X", "B"]
    assert len(route) == 3
    assert route._capacity == 4
    assert route.moves == 1


def test_chi_so_am():
    route = Route()
    for stop in ("A", "B", "C"):
        route.append(stop)

    route.insert(-1, "X")
    assert route.stops() == ["A", "B", "X", "C"]

    route.insert(-99, "Y")
    assert route.stops() == ["Y", "A", "B", "X", "C"]


def test_chi_so_vuot():
    route = Route()
    for stop in ("A", "B", "C"):
        route.append(stop)

    route.insert(99, "Z")
    assert route.stops() == ["A", "B", "C", "Z"]
    assert len(route) == 4
    assert route.moves == 0