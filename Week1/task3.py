from pathlib import Path
#ファイルの読み込み
current_dir = Path(__file__).resolve().parent
dictionary_path = current_dir / "words.txt"

try:
    with open(dictionary_path, "r", encoding="utf-8") as f:
        dictionary = f.read().split()
except FileNotFoundError:
    print(f"エラー: {dictionary_path.name} が見つかりません")

small_query_path = current_dir / "small.txt"

try:
    with open(small_query_path, "r", encoding="utf-8") as f:
        small_query = f.read().split()
except FileNotFoundError:
    print(f"エラー: {dictionary_path.name} が見つかりません")

large_query_path = current_dir / "small.txt"

try:
    with open(large_query_path, "r", encoding="utf-8") as f:
        large_query = f.read().split()
except FileNotFoundError:
    print(f"エラー: {dictionary_path.name} が見つかりません")
