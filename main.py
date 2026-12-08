import os
from pathlib import Path
import shutil

def main():
    # Resolve entry path using MAKEFUN_BOT_DIR environment variable
    src = Path(os.environ.get('MAKEFUN_BOT_DIR', '.')) / 'entry.txt'
    out_dir = Path('/output')
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, out_dir / 'entry.txt')

if __name__ == '__main__':
    main()
