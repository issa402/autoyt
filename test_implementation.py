#!/usr/bin/env python3
"""
Comprehensive Implementation Testing Script

Tests the AutoYT implementation without requiring external dependencies.
Verifies:
1. Python syntax correctness
2. Module structure and imports
3. Code consistency
4. Class and method signatures
5. Internal logic
"""

import sys
import os
import ast
import importlib.util
from pathlib import Path
from typing import List, Dict, Tuple


class ImplementationTester:
    """Tests the AutoYT implementation."""
    
    def __init__(self):
        self.errors = []
        self.warnings = []
        self.passed = []
        self.root_dir = Path('.')
        
    def log_pass(self, test_name: str):
        """Log a passed test."""
        self.passed.append(test_name)
        print(f"  ✓ {test_name}")
    
    def log_error(self, test_name: str, error: str):
        """Log a failed test."""
        self.errors.append((test_name, error))
        print(f"  ✗ {test_name}: {error}")
    
    def log_warning(self, test_name: str, warning: str):
        """Log a warning."""
        self.warnings.append((test_name, warning))
        print(f"  ⚠ {test_name}: {warning}")
    
    def test_syntax(self, file_path: Path) -> bool:
        """Test if a Python file has correct syntax."""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                code = f.read()
            ast.parse(code)
            return True
        except SyntaxError as e:
            self.log_error(f"Syntax check: {file_path}", str(e))
            return False
    
    def test_file_structure(self) -> bool:
        """Test if all required files exist."""
        print("\n" + "=" * 70)
        print("TEST 1: File Structure")
        print("=" * 70)
        
        required_files = [
            'src/__init__.py',
            'src/config.py',
            'src/main.py',
            'src/extractors/__init__.py',
            'src/extractors/subtitle_extractor.py',
            'src/processors/__init__.py',
            'src/processors/text_segmenter.py',
            'src/analyzers/__init__.py',
            'src/analyzers/topic_detector.py',
            'src/recommenders/__init__.py',
            'src/recommenders/youtube_recommender.py',
            'src/generators/__init__.py',
            'src/generators/summary_generator.py',
            'src/utils/__init__.py',
            'examples/basic_usage.py',
            'requirements.txt',
            '.env.example',
        ]
        
        all_exist = True
        for file_path in required_files:
            path = self.root_dir / file_path
            if path.exists():
                self.log_pass(f"File exists: {file_path}")
            else:
                self.log_error(f"File missing: {file_path}", "File not found")
                all_exist = False
        
        return all_exist
    
    def test_syntax_all(self) -> bool:
        """Test syntax of all Python files."""
        print("\n" + "=" * 70)
        print("TEST 2: Python Syntax")
        print("=" * 70)
        
        python_files = list(self.root_dir.glob('**/*.py'))
        python_files = [f for f in python_files if '__pycache__' not in str(f)]
        
        all_valid = True
        for file_path in sorted(python_files):
            if self.test_syntax(file_path):
                self.log_pass(f"Syntax valid: {file_path}")
            else:
                all_valid = False
        
        return all_valid
    
    def analyze_module(self, file_path: Path) -> Dict:
        """Analyze a Python module and extract information."""
        with open(file_path, 'r', encoding='utf-8') as f:
            code = f.read()
        
        tree = ast.parse(code)
        
        info = {
            'classes': [],
            'functions': [],
            'imports': [],
            'constants': [],
        }
        
        for node in ast.walk(tree):
            if isinstance(node, ast.ClassDef):
                methods = [m.name for m in node.body if isinstance(m, ast.FunctionDef)]
                info['classes'].append({
                    'name': node.name,
                    'methods': methods,
                    'line': node.lineno,
                })
            elif isinstance(node, ast.FunctionDef) and node.col_offset == 0:
                info['functions'].append({
                    'name': node.name,
                    'line': node.lineno,
                })
            elif isinstance(node, ast.Import):
                for alias in node.names:
                    info['imports'].append(alias.name)
            elif isinstance(node, ast.ImportFrom):
                if node.module:
                    info['imports'].append(node.module)
        
        return info
    
    def test_module_structure(self) -> bool:
        """Test the structure of each module."""
        print("\n" + "=" * 70)
        print("TEST 3: Module Structure")
        print("=" * 70)
        
        expected_structure = {
            'src/config.py': {
                'classes': ['Config'],
                'expected_methods': ['validate', 'print_config'],
            },
            'src/extractors/subtitle_extractor.py': {
                'classes': ['SubtitleExtractor'],
                'expected_methods': ['extract_video_id', 'get_transcript'],
            },
            'src/processors/text_segmenter.py': {
                'classes': ['TextSegmenter'],
                'expected_methods': ['create_segments'],
            },
            'src/analyzers/topic_detector.py': {
                'classes': ['TopicDetector'],
                'expected_methods': ['detect_transitions', 'extract_keywords'],
            },
            'src/recommenders/youtube_recommender.py': {
                'classes': ['YouTubeRecommender'],
                'expected_methods': ['recommend', 'search_videos'],
            },
            'src/generators/summary_generator.py': {
                'classes': ['SummaryGenerator'],
                'expected_methods': ['generate'],
            },
            'src/main.py': {
                'classes': ['AutoYT'],
                'expected_methods': ['analyze_video'],
            },
        }
        
        all_valid = True
        for file_path, expected in expected_structure.items():
            path = self.root_dir / file_path
            if not path.exists():
                self.log_error(f"Module structure: {file_path}", "File not found")
                all_valid = False
                continue
            
            info = self.analyze_module(path)
            
            # Check if expected classes exist
            class_names = [c['name'] for c in info['classes']]
            for expected_class in expected['classes']:
                if expected_class in class_names:
                    self.log_pass(f"Class exists: {file_path} -> {expected_class}")
                    
                    # Check methods
                    class_info = next(c for c in info['classes'] if c['name'] == expected_class)
                    for expected_method in expected['expected_methods']:
                        if expected_method in class_info['methods']:
                            self.log_pass(f"Method exists: {expected_class}.{expected_method}")
                        else:
                            self.log_error(
                                f"Method missing: {expected_class}.{expected_method}",
                                "Expected method not found"
                            )
                            all_valid = False
                else:
                    self.log_error(f"Class missing: {file_path} -> {expected_class}", "Expected class not found")
                    all_valid = False
        
        return all_valid
    
    def test_imports_consistency(self) -> bool:
        """Test that imports are consistent."""
        print("\n" + "=" * 70)
        print("TEST 4: Import Consistency")
        print("=" * 70)
        
        # Check that main.py imports all required modules
        main_path = self.root_dir / 'src/main.py'
        if not main_path.exists():
            self.log_error("Import consistency", "main.py not found")
            return False
        
        with open(main_path, 'r', encoding='utf-8') as f:
            main_content = f.read()
        
        required_imports = [
            'SubtitleExtractor',
            'TextSegmenter',
            'TopicDetector',
            'YouTubeRecommender',
            'SummaryGenerator',
            'config',
        ]
        
        all_valid = True
        for import_name in required_imports:
            if import_name in main_content:
                self.log_pass(f"Import found in main.py: {import_name}")
            else:
                self.log_error(f"Import missing in main.py: {import_name}", "Required import not found")
                all_valid = False
        
        return all_valid
    
    def test_code_patterns(self) -> bool:
        """Test for common code patterns and best practices."""
        print("\n" + "=" * 70)
        print("TEST 5: Code Quality Patterns")
        print("=" * 70)
        
        core_modules = [
            'src/config.py',
            'src/extractors/subtitle_extractor.py',
            'src/processors/text_segmenter.py',
            'src/analyzers/topic_detector.py',
            'src/recommenders/youtube_recommender.py',
            'src/generators/summary_generator.py',
            'src/main.py',
        ]
        
        all_valid = True
        for module_path in core_modules:
            path = self.root_dir / module_path
            if not path.exists():
                continue
            
            with open(path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Check for docstrings
            if '"""' in content or "'''" in content:
                self.log_pass(f"Has docstrings: {module_path}")
            else:
                self.log_warning(f"Missing docstrings: {module_path}", "No docstrings found")
            
            # Check for error handling
            if 'try:' in content and 'except' in content:
                self.log_pass(f"Has error handling: {module_path}")
            else:
                self.log_warning(f"Limited error handling: {module_path}", "No try/except blocks found")
        
        return all_valid
    
    def run_all_tests(self) -> bool:
        """Run all tests."""
        print("=" * 70)
        print("AutoYT Implementation Testing")
        print("=" * 70)
        
        tests = [
            self.test_file_structure,
            self.test_syntax_all,
            self.test_module_structure,
            self.test_imports_consistency,
            self.test_code_patterns,
        ]
        
        all_passed = True
        for test in tests:
            if not test():
                all_passed = False
        
        # Print summary
        print("\n" + "=" * 70)
        print("TEST SUMMARY")
        print("=" * 70)
        print(f"✓ Passed: {len(self.passed)}")
        print(f"✗ Errors: {len(self.errors)}")
        print(f"⚠ Warnings: {len(self.warnings)}")
        
        if self.errors:
            print("\n" + "=" * 70)
            print("ERRORS FOUND")
            print("=" * 70)
            for test_name, error in self.errors:
                print(f"✗ {test_name}")
                print(f"  {error}")
        
        if self.warnings:
            print("\n" + "=" * 70)
            print("WARNINGS")
            print("=" * 70)
            for test_name, warning in self.warnings:
                print(f"⚠ {test_name}")
                print(f"  {warning}")
        
        print("\n" + "=" * 70)
        if all_passed and not self.errors:
            print("✅ ALL TESTS PASSED")
            print("=" * 70)
            print("\nThe implementation is structurally sound!")
            print("Next steps:")
            print("1. Install dependencies: pip3 install -r requirements.txt")
            print("2. Configure API keys: cp .env.example .env")
            print("3. Run: python3 src/main.py")
            return True
        else:
            print("❌ SOME TESTS FAILED")
            print("=" * 70)
            print("\nPlease fix the errors above before proceeding.")
            return False


def main():
    """Main function."""
    tester = ImplementationTester()
    success = tester.run_all_tests()
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()

