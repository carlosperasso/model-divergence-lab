import argparse,json
from pathlib import Path
from .core import compare

def main():
 p=argparse.ArgumentParser();p.add_argument('files',nargs='+',type=Path);a=p.parse_args()
 responses={f.stem:f.read_text(encoding='utf-8') for f in a.files}
 print(json.dumps(compare(responses),indent=2,ensure_ascii=False))
if __name__=='__main__':main()
