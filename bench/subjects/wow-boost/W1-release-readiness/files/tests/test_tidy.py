from csvtidy.cli import tidy


def test_trims_cells():
    assert tidy([[" a ", "b "]]) == [["a", "b"]]


def test_drops_empty_rows():
    assert tidy([["", " "], ["x"]]) == [["x"]]
