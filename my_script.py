import sys
from pathlib import Path
from colorama import init, Fore, Style

init(autoreset=True)

DIR_COLOR = Fore.CYAN + Style.BRIGHT
FILE_COLOR = Fore.GREEN
DIM = Style.DIM

def iter_entries_sorted(p: Path):
    """Повертає вміст директорії: спочатку папки, потім файли; алфавітно."""
    try:
        entries = list(p.iterdir())
    except PermissionError:

        print(f"{DIM}│   [permission denied]: {p}{Style.RESET_ALL}")
        return []

    return sorted(entries, key=lambda e: (e.is_file(), e.name.lower()))

def print_tree(root: Path, prefix: str = ""):
    entries = iter_entries_sorted(root)
    count = len(entries)
    for idx, entry in enumerate(entries):
        last = (idx == count - 1)
        connector = "└── " if last else "├── "

        if entry.is_dir():
            label = f"{DIR_COLOR}📂 {entry.name}{Style.RESET_ALL}"
        elif entry.is_symlink():
            label = f"{FILE_COLOR}🔗 {entry.name}{Style.RESET_ALL}{DIM} -> {entry.resolve(strict=False)}{Style.RESET_ALL}"
        else:
            label = f"{FILE_COLOR}📜 {entry.name}{Style.RESET_ALL}"

        print(prefix + connector + label)


        if entry.is_dir():
            extension = "    " if last else "│   "
            try:
                print_tree(entry, prefix + extension)
            except PermissionError:
                print(prefix + extension + f"{DIM}[permission denied]{Style.RESET_ALL}")
            except OSError as e:
                print(prefix + extension + f"{DIM}[os error: {e}]{Style.RESET_ALL}")

def main():
    if len(sys.argv) < 2:
        script = Path(sys.argv[0]).name
        print(
            f"Використання:\n  python {script} /шлях/до/директорії\n\n"
            f"Приклад:\n  python {script} /Users/me/picture"
        )
        sys.exit(1)

    root = Path(sys.argv[1]).expanduser().resolve(strict=False)

    if not root.exists():
        print(f"❌ Шлях не існує: {root}")
        sys.exit(2)
    if not root.is_dir():
        print(f"❌ Це не директорія: {root}")
        sys.exit(3)

    print(f"{DIR_COLOR}📦 {root}{Style.RESET_ALL}")
    print_tree(root)

if __name__ == "__main__":
    main()
print(main)