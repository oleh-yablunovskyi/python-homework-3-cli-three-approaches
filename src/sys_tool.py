import sys

# minimal sys.argv-based CLI
def main(argv=None) -> None:
    argv = sys.argv[1:] if argv is None else argv
    if any(arg in ("-h", "--help") for arg in argv):
        print("Usage: python src/sys_tool.py [--help]\nPrints 'command line' when run directly.")
        return
    print("command line")

if __name__ == "__main__":
    main()
