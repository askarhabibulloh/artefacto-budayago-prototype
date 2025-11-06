#!/usr/bin/env python3
"""
Setup script untuk ArteFacto
Otomatis setup virtual environment dan install dependencies
"""

import os
import sys
import subprocess
import platform

def run_command(command, description):
    """Jalankan command dan tampilkan hasilnya"""
    print(f"🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} berhasil")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} gagal: {e}")
        print(f"Error output: {e.stderr}")
        return False

def check_python():
    """Check versi Python"""
    print("🐍 Checking Python version...")
    version = sys.version_info
    if version.major >= 3 and version.minor >= 8:
        print(f"✅ Python {version.major}.{version.minor}.{version.micro} - OK")
        return True
    else:
        print(f"❌ Python {version.major}.{version.minor}.{version.micro} - Perlu Python 3.8+")
        return False

def setup_venv():
    """Setup virtual environment"""
    if os.path.exists('venv'):
        print("📁 Virtual environment sudah ada")
        return True
    
    return run_command("python3 -m venv venv", "Membuat virtual environment")

def activate_and_install():
    """Aktivasi venv dan install dependencies"""
    system = platform.system()
    
    if system == "Windows":
        activate_cmd = "venv\\Scripts\\activate"
        pip_cmd = "venv\\Scripts\\pip"
    else:
        activate_cmd = "source venv/bin/activate"
        pip_cmd = "venv/bin/pip"
    
    # Install dependencies
    install_cmd = f"{pip_cmd} install -r requirements.txt"
    return run_command(install_cmd, "Installing dependencies")

def run_tests():
    """Jalankan test"""
    return run_command("python3 simple_test.py", "Running tests")

def main():
    """Main setup function"""
    print("🏛️  ArteFacto Setup Script")
    print("=" * 50)
    
    # Check Python version
    if not check_python():
        print("❌ Setup gagal: Python version tidak sesuai")
        return False
    
    # Setup virtual environment
    if not setup_venv():
        print("❌ Setup gagal: Tidak bisa membuat virtual environment")
        return False
    
    # Install dependencies
    if not activate_and_install():
        print("❌ Setup gagal: Tidak bisa install dependencies")
        return False
    
    # Run tests
    if not run_tests():
        print("⚠️  Setup selesai tapi ada test yang gagal")
        return False
    
    print("\n" + "=" * 50)
    print("🎉 Setup berhasil!")
    print("\n📋 Langkah selanjutnya:")
    
    system = platform.system()
    if system == "Windows":
        print("   1. Aktivasi virtual environment: venv\\Scripts\\activate")
    else:
        print("   1. Aktivasi virtual environment: source venv/bin/activate")
    
    print("   2. Jalankan aplikasi: python3 run.py")
    print("   3. Buka browser: http://localhost:5000")
    
    return True

if __name__ == '__main__':
    success = main()
    sys.exit(0 if success else 1)