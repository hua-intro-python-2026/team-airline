#from app.storage import load_records

def test_load_converts_numbers(tmp_path):
    data = tmp_path / "records.csv"
    data.write_text("flight,to,seats,booked\nA1 251,LCA,200,200\nA5 779,NRT,180,171\n", encoding="utf-8")
    assert load_records(data) == [{"flight": "A1 251", "to": "LCA", "seats": 200, "booked": 200},
                                  {"flight": "A5 779", "to": "NRT", "seats": 180, "booked": 171}]

def test_load_one_bad_row(tmp_path):
    data = tmp_path / "records.csv"
    data.write_text("flight,to,seats,booked\nA1 251,LCA,ATH,200\nA5 779,NRT,180,171\n", encoding="utf-8")
    assert load_records(data) == [{"flight": "A5 779", "to": "NRT", "seats": 180, "booked": 171}]

def test_load_empty_list(tmp_path):
    data = tmp_path / "records.csv"
    data.write_text("flight,to,seats,booked\n", encoding="utf-8")
    assert load_records(data) == []
