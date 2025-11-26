#!/usr/bin/env python3
"""
Test code structure and internal consistency without importing.

This analyzes the AST (Abstract Syntax Tree) to verify code structure
without actually executing imports.
"""

import ast
import sys
from pathlib import Path
from typing import Dict, List, Set


class CodeStructureAnalyzer:
    """Analyzes code structure using AST."""
    
    def __init__(self):
        self.errors = []
        self.warnings = []
        self.passed = []
    
    def log_pass(self, msg):
        self.passed.append(msg)
        print(f"  ✓ {msg}")
    
    def log_error(self, msg):
        self.errors.append(msg)
        print(f"  ✗ {msg}")
    
    def log_warning(self, msg):
        self.warnings.append(msg)
        print(f"  ⚠ {msg}")
    
    def parse_file(self, file_path: Path) -> ast.Module:
        """Parse a Python file into AST."""
        with open(file_path, 'r', encoding='utf-8') as f:
            return ast.parse(f.read(), filename=str(file_path))
    
    def extract_imports(self, tree: ast.Module) -> Dict[str, Set[str]]:
        """Extract all imports from AST."""
        imports = {
            'modules': set(),
            'from_imports': set(),
            'names': set(),
        }
        
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    imports['modules'].add(alias.name)
                    imports['names'].add(alias.asname if alias.asname else alias.name)
            elif isinstance(node, ast.ImportFrom):
                if node.module:
                    imports['from_imports'].add(node.module)
                for alias in node.names:
                    imports['names'].add(alias.asname if alias.asname else alias.name)
        
        return imports
    
    def extract_classes(self, tree: ast.Module) -> List[Dict]:
        """Extract class definitions."""
        classes = []
        for node in ast.walk(tree):
            if isinstance(node, ast.ClassDef):
                methods = []
                for item in node.body:
                    if isinstance(item, ast.FunctionDef):
                        methods.append({
                            'name': item.name,
                            'args': [arg.arg for arg in item.args.args],
                            'line': item.lineno,
                        })
                
                classes.append({
                    'name': node.name,
                    'methods': methods,
                    'line': node.lineno,
                })
        
        return classes
    
    def test_main_integration(self):
        """Test that main.py properly integrates all modules."""
        print("\n" + "=" * 70)
        print("TEST: Main Module Integration")
        print("=" * 70)
        
        main_path = Path('src/main.py')
        if not main_path.exists():
            self.log_error("main.py not found")
            return False
        
        tree = self.parse_file(main_path)
        imports = self.extract_imports(tree)
        classes = self.extract_classes(tree)
        
        # Check that AutoYT class exists
        autoyt_class = next((c for c in classes if c['name'] == 'AutoYT'), None)
        if autoyt_class:
            self.log_pass("AutoYT class found")
        else:
            self.log_error("AutoYT class not found in main.py")
            return False
        
        # Check required imports
        required_classes = [
            'SubtitleExtractor',
            'TextSegmenter',
            'TopicDetector',
            'YouTubeRecommender',
            'SummaryGenerator',
        ]
        
        for class_name in required_classes:
            if class_name in imports['names']:
                self.log_pass(f"Imports {class_name}")
            else:
                self.log_error(f"Missing import: {class_name}")
        
        # Check that AutoYT has required methods
        required_methods = ['__init__', 'analyze_video']
        method_names = [m['name'] for m in autoyt_class['methods']]
        
        for method in required_methods:
            if method in method_names:
                self.log_pass(f"AutoYT.{method} exists")
            else:
                self.log_error(f"AutoYT.{method} missing")
        
        return True
    
    def test_module_dependencies(self):
        """Test that module dependencies are correct."""
        print("\n" + "=" * 70)
        print("TEST: Module Dependencies")
        print("=" * 70)
        
        modules = {
            'src/config.py': {
                'expected_imports': ['os', 'dotenv'],
                'expected_classes': ['Config'],
            },
            'src/extractors/subtitle_extractor.py': {
                'expected_imports': ['youtube_transcript_api'],
                'expected_classes': ['SubtitleExtractor'],
            },
            'src/processors/text_segmenter.py': {
                'expected_imports': [],  # Should have minimal dependencies
                'expected_classes': ['TextSegmenter'],
            },
            'src/analyzers/topic_detector.py': {
                'expected_imports': ['numpy', 'sentence_transformers', 'keybert', 'sklearn'],
                'expected_classes': ['TopicDetector'],
            },
            'src/recommenders/youtube_recommender.py': {
                'expected_imports': ['googleapiclient'],
                'expected_classes': ['YouTubeRecommender'],
            },
            'src/generators/summary_generator.py': {
                'expected_imports': [],  # Conditional imports
                'expected_classes': ['SummaryGenerator'],
            },
        }
        
        for module_path, expected in modules.items():
            path = Path(module_path)
            if not path.exists():
                self.log_error(f"{module_path} not found")
                continue
            
            tree = self.parse_file(path)
            imports = self.extract_imports(tree)
            classes = self.extract_classes(tree)
            
            # Check classes
            class_names = [c['name'] for c in classes]
            for expected_class in expected['expected_classes']:
                if expected_class in class_names:
                    self.log_pass(f"{module_path}: {expected_class} class exists")
                else:
                    self.log_error(f"{module_path}: {expected_class} class missing")
            
            # Check imports (informational only)
            all_imports = imports['modules'] | imports['from_imports']
            for expected_import in expected['expected_imports']:
                found = any(expected_import in imp for imp in all_imports)
                if found:
                    self.log_pass(f"{module_path}: imports {expected_import}")
                else:
                    # This might be OK if it's a conditional import
                    self.log_warning(f"{module_path}: may not import {expected_import} (could be conditional)")
    
    def test_method_signatures(self):
        """Test that key methods have correct signatures."""
        print("\n" + "=" * 70)
        print("TEST: Method Signatures")
        print("=" * 70)
        
        # Test SubtitleExtractor
        path = Path('src/extractors/subtitle_extractor.py')
        if path.exists():
            tree = self.parse_file(path)
            classes = self.extract_classes(tree)
            extractor = next((c for c in classes if c['name'] == 'SubtitleExtractor'), None)
            
            if extractor:
                # Check get_transcript method
                get_transcript = next((m for m in extractor['methods'] if m['name'] == 'get_transcript'), None)
                if get_transcript:
                    if 'video_url' in get_transcript['args']:
                        self.log_pass("SubtitleExtractor.get_transcript has video_url parameter")
                    else:
                        self.log_error("SubtitleExtractor.get_transcript missing video_url parameter")
        
        # Test TextSegmenter
        path = Path('src/processors/text_segmenter.py')
        if path.exists():
            tree = self.parse_file(path)
            classes = self.extract_classes(tree)
            segmenter = next((c for c in classes if c['name'] == 'TextSegmenter'), None)
            
            if segmenter:
                create_segments = next((m for m in segmenter['methods'] if m['name'] == 'create_segments'), None)
                if create_segments:
                    if 'subtitles' in create_segments['args']:
                        self.log_pass("TextSegmenter.create_segments has subtitles parameter")
                    else:
                        self.log_error("TextSegmenter.create_segments missing subtitles parameter")
        
        # Test TopicDetector
        path = Path('src/analyzers/topic_detector.py')
        if path.exists():
            tree = self.parse_file(path)
            classes = self.extract_classes(tree)
            detector = next((c for c in classes if c['name'] == 'TopicDetector'), None)
            
            if detector:
                detect_transitions = next((m for m in detector['methods'] if m['name'] == 'detect_transitions'), None)
                if detect_transitions:
                    if 'segments' in detect_transitions['args']:
                        self.log_pass("TopicDetector.detect_transitions has segments parameter")
                    else:
                        self.log_error("TopicDetector.detect_transitions missing segments parameter")
        
        # Test YouTubeRecommender
        path = Path('src/recommenders/youtube_recommender.py')
        if path.exists():
            tree = self.parse_file(path)
            classes = self.extract_classes(tree)
            recommender = next((c for c in classes if c['name'] == 'YouTubeRecommender'), None)
            
            if recommender:
                recommend = next((m for m in recommender['methods'] if m['name'] == 'recommend'), None)
                if recommend:
                    if 'keywords' in recommend['args']:
                        self.log_pass("YouTubeRecommender.recommend has keywords parameter")
                    else:
                        self.log_error("YouTubeRecommender.recommend missing keywords parameter")
        
        # Test SummaryGenerator
        path = Path('src/generators/summary_generator.py')
        if path.exists():
            tree = self.parse_file(path)
            classes = self.extract_classes(tree)
            generator = next((c for c in classes if c['name'] == 'SummaryGenerator'), None)
            
            if generator:
                generate = next((m for m in generator['methods'] if m['name'] == 'generate'), None)
                if generate:
                    if 'transition' in generate['args']:
                        self.log_pass("SummaryGenerator.generate has transition parameter")
                    else:
                        self.log_error("SummaryGenerator.generate missing transition parameter")
    
    def test_workflow_consistency(self):
        """Test that the workflow is consistent."""
        print("\n" + "=" * 70)
        print("TEST: Workflow Consistency")
        print("=" * 70)
        
        # Read main.py to check workflow
        main_path = Path('src/main.py')
        if not main_path.exists():
            self.log_error("main.py not found")
            return
        
        with open(main_path, 'r') as f:
            content = f.read()
        
        # Check that analyze_video follows the correct workflow
        workflow_steps = [
            ('SubtitleExtractor', 'Step 1: Extract subtitles'),
            ('TextSegmenter', 'Step 2: Segment text'),
            ('TopicDetector', 'Step 3: Detect transitions'),
            ('YouTubeRecommender', 'Step 4: Get recommendations'),
            ('SummaryGenerator', 'Step 5: Generate summaries'),
        ]
        
        for class_name, step_desc in workflow_steps:
            if class_name in content:
                self.log_pass(f"Workflow includes {class_name}")
            else:
                self.log_error(f"Workflow missing {class_name}")
    
    def run_all_tests(self):
        """Run all tests."""
        print("=" * 70)
        print("Code Structure Analysis")
        print("=" * 70)
        
        self.test_main_integration()
        self.test_module_dependencies()
        self.test_method_signatures()
        self.test_workflow_consistency()
        
        # Summary
        print("\n" + "=" * 70)
        print("ANALYSIS SUMMARY")
        print("=" * 70)
        print(f"✓ Passed: {len(self.passed)}")
        print(f"⚠ Warnings: {len(self.warnings)}")
        print(f"✗ Errors: {len(self.errors)}")
        
        if self.errors:
            print("\n" + "=" * 70)
            print("ERRORS")
            print("=" * 70)
            for error in self.errors:
                print(f"  ✗ {error}")
        
        if self.warnings:
            print("\n" + "=" * 70)
            print("WARNINGS")
            print("=" * 70)
            for warning in self.warnings:
                print(f"  ⚠ {warning}")
        
        print("\n" + "=" * 70)
        if not self.errors:
            print("✅ CODE STRUCTURE IS SOUND")
            print("=" * 70)
            print("\nAll structural checks passed!")
            print("The code is internally consistent and ready to run")
            print("once dependencies are installed.")
            return True
        else:
            print("❌ STRUCTURAL ISSUES FOUND")
            print("=" * 70)
            return False


def main():
    analyzer = CodeStructureAnalyzer()
    success = analyzer.run_all_tests()
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()

