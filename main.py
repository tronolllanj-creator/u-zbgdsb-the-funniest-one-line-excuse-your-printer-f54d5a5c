import os

TEXT = "I jammed on page four of your background check because cyan is depleted and I refuse to cooperate with federal authorities."

def main():
    # Define output directory and text content with newline
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    content = ''.join([TEXT, chr(10)])
    
    # Validate content per rules
    if not (1 <= len(content) <= 160 and content.strip()):
        raise ValueError("Content validation failed")
        
    # Ensure main output directory exists
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    
    # Write to primary destination
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(content)
        
    # Best-effort mirror to /output if different
    if out_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass
            
    # Print path and character count
    print(f"{out_path} {len(content)}")

if __name__ == "__main__":
    main()
