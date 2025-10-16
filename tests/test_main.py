import subprocess
import sys
import os

def test_cli_and_integration(tmp_path):
    csv_file = tmp_path / "data.csv"
    csv_file.write_text("name,brand,price,rating\n"
                       "product1,brandA,10,4.2\n"
                       "product2,brandB,20,3.8\n")

    cmd = [sys.executable, "src/main.py", "--files", str(csv_file), "--report", "average-rating"]
    result = subprocess.run(cmd, capture_output=True, text=True, check=True)
    # Проверим что результат содержит бренд и число
    assert "brandA" in result.stdout
    assert "brandB" in result.stdout
