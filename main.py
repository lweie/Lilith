from core.identity import load_identity

def main():
    identity = load_identity()
    print(f"{identity["name_en"]} is always here")
    
if __name__ == "__main__":
    main()