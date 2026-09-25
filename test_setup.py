#!/usr/bin/env python3
"""
Test script to verify setup and configuration
"""

import sys
import logging
from pathlib import Path

# Setup
sys.path.insert(0, str(Path(__file__).parent))

logging.basicConfig(level=logging.INFO, format='%(message)s')
logger = logging.getLogger(__name__)

def check_dependencies():
    """Check if all required packages are installed"""
    logger.info("🔍 Checking dependencies...")

    required = [
        "google.auth",
        "google.oauth2",
        "google_auth_oauthlib",
        "googleapiclient",
        "imaplib",
        "dotenv"
    ]

    for package in required:
        try:
            __import__(package)
            logger.info(f"  ✅ {package}")
        except ImportError:
            logger.error(f"  ❌ {package} - Install with: pip install {package}")
            return False

    return True

def check_config():
    """Check if .env file exists and has required fields"""
    logger.info("\n🔍 Checking configuration...")

    if not Path(".env").exists():
        logger.error("  ❌ .env file not found")
        logger.info("     Run: cp .env.example .env")
        return False

    logger.info("  ✅ .env file found")

    from dotenv import load_dotenv
    import os

    load_dotenv()

    required_vars = [
        "GMAIL_USER",
        "GMAIL_PASSWORD",
        "GOOGLE_SHEET_ID"
    ]

    all_set = True
    for var in required_vars:
        if os.getenv(var):
            logger.info(f"  ✅ {var}")
        else:
            logger.error(f"  ❌ {var} not set in .env")
            all_set = False

    return all_set

def check_credentials():
    """Check if Google credentials exist"""
    logger.info("\n🔍 Checking Google credentials...")

    if Path("credentials.json").exists():
        logger.info("  ✅ credentials.json found")
        return True
    else:
        logger.warning("  ⚠️  credentials.json not found")
        logger.info("     Download from Google Cloud Console and place in project root")
        return False

def check_modules():
    """Check if all modules can be imported"""
    logger.info("\n🔍 Checking modules...")

    modules = [
        "src.config",
        "src.gmail_client",
        "src.payment_parser",
        "src.categorizer",
        "src.sheets_client"
    ]

    for module in modules:
        try:
            __import__(module)
            logger.info(f"  ✅ {module}")
        except ImportError as e:
            logger.error(f"  ❌ {module} - {e}")
            return False

    return True

def main():
    """Run all checks"""
    logger.info("=" * 60)
    logger.info("📋 Payment Tracker - Setup Verification")
    logger.info("=" * 60)

    checks = [
        ("Dependencies", check_dependencies),
        ("Configuration", check_config),
        ("Credentials", check_credentials),
        ("Modules", check_modules)
    ]

    results = []
    for name, check_func in checks:
        try:
            result = check_func()
            results.append((name, result))
        except Exception as e:
            logger.error(f"Error during {name} check: {e}")
            results.append((name, False))

    # Summary
    logger.info("\n" + "=" * 60)
    logger.info("📊 Summary")
    logger.info("=" * 60)

    for name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        logger.info(f"{name}: {status}")

    all_passed = all(result for _, result in results)

    if all_passed:
        logger.info("\n✅ All checks passed! Ready to run:")
        logger.info("   python src/main.py")
    else:
        logger.info("\n❌ Some checks failed. Review the errors above.")

    return all_passed

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
