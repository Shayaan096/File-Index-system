import os
from indexer import scan_directory
from search import search_file

def print_banner():
    print("=" * 40)
    print("      SMART FILE INDEX SYSTEM")
    print("=" * 40)

def main():
    while True:
        print_banner()
        print("1. [Index] Scan a directory")
        print("2. [Search] Find files by name")
        print("3. [Exit] Close the program")
        print("-" * 40)
        
        choice = input("Select an option (1-3): ").strip()

        if choice == "1":
            print("\nTip: You can use '.' for current directory")
            path = input("Enter directory path to index: ").strip()
            if path:
                scan_directory(os.path.abspath(path))
            else:
                print("Invalid path.")
        elif choice == "2":
            keyword = input("\nEnter file name or keyword to search: ").strip()
            if keyword:
                search_file(keyword)
            else:
                print("Please enter a search keyword.")
        elif choice == "3":
            print("\nExiting program... Goodbye!")
            break
        else:
            print("\n[!] Invalid choice, please try again.")
        
        input("\nPress Enter to return to menu...")
        # Clear screen would be nice but OS dependent, skipping for portability

if __name__ == "__main__":
    main()
