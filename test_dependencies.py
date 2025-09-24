def check_dependencies():
    dependencies = {
        "fastapi": "0.104.1",
        "uvicorn": "0.24.0",
        "sqlalchemy": "2.0.23",
        "pydantic": "1.10.23",
        "greenlet": "3.0.3"
    }
    
    print("Checking dependencies...")
    print("=" * 50)
    
    all_ok = True
    for package, expected_version in dependencies.items():
        try:
            mod = __import__(package)
            version = getattr(mod, '__version__', 'Unknown')
            status = "✓" if expected_version in version else "✗"
            print(f"{status} {package}: {version} (expected: {expected_version})")
            
            if expected_version not in version:
                all_ok = False
                
        except ImportError as e:
            print(f"✗ {package}: NOT INSTALLED - {e}")
            all_ok = False
    
    print("=" * 50)
    if all_ok:
        print("✓ All dependencies are installed correctly!")
    else:
        print("✗ Some dependencies are missing or have wrong versions!")
    
    return all_ok

if __name__ == "__main__":
    check_dependencies()