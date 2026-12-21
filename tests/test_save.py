from app.storage import save_records

def test_save_records_normal(tmp_path):
    data = tmp_path / "records.csv"
    records = [ {"flight": "A1 251", "to": "LCA", "seats": 200, "booked": 200},
                {"flight": "A5 779", "to": "NRT", "seats": 180, "booked": 171},
                {"flight": "A2 385", "to": "JFK", "seats": 350, "booked": 210},]
    count=save_records(records,data) 
    assert count==3
    content= data.read_text(encoding="utf-8")
    assert content==("flight,to,seats,booked\n"
                    "A1 251,LCA,200,200\n"
                    "A5 779,NRT,180,171\n"
                    "A2 385,JFK,350,210\n")  
    
def test_save_records_empty_list(tmp_path):
    data = tmp_path / "records.csv"
    records = []
    count = save_records(records, data)
    assert count==0
    content = data.read_text(encoding="utf-8")
    assert content == ("flight,to,seats,booked\n")

def test_save_records_skips_empty_dictonary(tmp_path):
    data = tmp_path / "records.csv"
    records = [
                {"flight": "A3 550", "to": "AKL", "seats": 100, "booked": 100},
                {}, ]
    count = save_records(records,data)
    assert count == 1
    content = data.read_text(encoding="utf-8")
    assert content == (
                        "flight,to,seats,booked\n"
                        "A3 550,AKL,100,100\n")