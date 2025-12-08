#!/usr/bin/env python3
"""
Setup validation script for Online Payment Fraud Detection System.
Run this script to verify your installation is correct.
"""

import sys
import os

def check_python_version():
    """Check if Python version is 3.8 or higher."""
    print("Checking Python version...")
    version = sys.version_info
    if version.major == 3 and version.minor >= 8:
        print(f"✓ Python {version.major}.{version.minor}.{version.micro} is installed (meets requirement: 3.8+)")
        return True
    else:
        print(f"✗ Python {version.major}.{version.minor}.{version.micro} detected. Python 3.8+ is required.")
        return False

def check_dependencies():
    """Check if all required packages are installed."""
    print("\nChecking dependencies...")
    
    # Read requirements from requirements.txt
    required_packages = []
    try:
        with open('requirements.txt', 'r') as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith('#'):
                    # Extract package name (handle version specifiers)
                    pkg = line.split('==')[0].split('>=')[0].split('<=')[0].split('~=')[0].strip()
                    # Map package names to import names
                    import_name = pkg
                    if pkg == 'scikit-learn':
                        import_name = 'sklearn'
                    elif pkg == 'streamlit_folium':
                        import_name = 'streamlit_folium'
                    required_packages.append((pkg, import_name))
    except FileNotFoundError:
        # Fallback to hardcoded list if requirements.txt is not found
        required_packages = [
            ('streamlit', 'streamlit'),
            ('pandas', 'pandas'),
            ('numpy', 'numpy'),
            ('scikit-learn', 'sklearn'),
            ('joblib', 'joblib'),
            ('plotly', 'plotly'),
            ('folium', 'folium'),
            ('streamlit_folium', 'streamlit_folium'),
            ('geocoder', 'geocoder')
        ]
    
    missing_packages = []
    for pkg_name, import_name in required_packages:
        try:
            __import__(import_name)
            print(f"✓ {pkg_name} is installed")
        except ImportError:
            print(f"✗ {pkg_name} is NOT installed")
            missing_packages.append(pkg_name)
    
    if missing_packages:
        print(f"\nMissing packages: {', '.join(missing_packages)}")
        print("Install them with: pip install -r requirements.txt")
        return False
    return True

def check_files():
    """Check if required files exist."""
    print("\nChecking required files...")
    required_files = [
        'app.py',
        'fraud_model.pkl',
        'requirements.txt',
        'README.md'
    ]
    
    missing_files = []
    for file in required_files:
        if os.path.exists(file):
            print(f"✓ {file} exists")
        else:
            print(f"✗ {file} is missing")
            missing_files.append(file)
    
    if missing_files:
        print(f"\nMissing files: {', '.join(missing_files)}")
        return False
    return True

def test_model_loading():
    """Test if the model can be loaded."""
    print("\nTesting model loading...")
    try:
        import joblib
        model = joblib.load('fraud_model.pkl')
        print("✓ Model loaded successfully")
        return True
    except Exception as e:
        print(f"✗ Failed to load model: {str(e)}")
        return False

def main():
    """Run all validation checks."""
    print("=" * 60)
    print("Online Payment Fraud Detection - Setup Validation")
    print("=" * 60)
    
    checks = [
        ("Python Version", check_python_version()),
        ("Dependencies", check_dependencies()),
        ("Required Files", check_files()),
        ("Model Loading", test_model_loading())
    ]
    
    print("\n" + "=" * 60)
    print("VALIDATION SUMMARY")
    print("=" * 60)
    
    all_passed = True
    for check_name, passed in checks:
        status = "✓ PASSED" if passed else "✗ FAILED"
        print(f"{check_name}: {status}")
        if not passed:
            all_passed = False
    
    print("=" * 60)
    
    if all_passed:
        print("\n🎉 All checks passed! You're ready to run the application.")
        print("\nTo start the app, run:")
        print("    streamlit run app.py")
    else:
        print("\n⚠️  Some checks failed. Please fix the issues above.")
        print("\nFor help, see:")
        print("    - README.md for installation instructions")
        print("    - QUICKSTART.md for a quick start guide")
    
    return 0 if all_passed else 1

if __name__ == "__main__":
    sys.exit(main())
