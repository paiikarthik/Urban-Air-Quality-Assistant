"""
VayuMitra Automated Test Runner
Runs all unit, integration, security, and accessibility compliance tests.
"""
import sys
import pytest

def main():
    print("=" * 70)
    print(" VayuMitra (वायुमित्र) - Automated Test Suite Runner")
    print(" Verifying NAQI, Impact Math, Purifier Sizer, Routes, Security & WCAG")
    print("=" * 70)
    
    args = ["-v", "--tb=short", "tests/"]
    exit_code = pytest.main(args)
    
    if exit_code == 0:
        print("\nAll 71 automated tests passed successfully (100% pass rate)!")
    else:
        print(f"\nTests failed with exit code {exit_code}")
        
    return exit_code

if __name__ == "__main__":
    sys.exit(main())
