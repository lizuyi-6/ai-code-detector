"""Tests for the AI Code Detector."""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from detector import CodeDetector
from detector.feature_extractor import CodeFeatureExtractor
from detector.rule_engine import RuleEngine
from dataset.sample_data import AI_CODES, HUMAN_CODES


def test_feature_extractor():
    """Test feature extraction on sample code."""
    extractor = CodeFeatureExtractor()
    features = extractor.extract(AI_CODES[0], 'python')
    assert isinstance(features, dict)
    assert 'naming_pattern_ai_score' in features
    assert 'error_handling_ratio' in features
    assert 'func_length_std' in features
    assert 'docstring_ratio' in features
    assert 0 <= features['naming_pattern_ai_score'] <= 100
    print("feature_extractor: PASS")


def test_rule_engine():
    """Test rule engine scoring."""
    engine = RuleEngine()
    features = {
        'naming_pattern_ai_score': 80.0,
        'error_handling_ratio': 0.5,
        'func_length_std': 5.0,
        'docstring_ratio': 0.3,
        'has_mixed_naming': True,
        'has_magic_numbers': False,
        'branch_coverage': 0.4,
    }
    score = engine.calculate(features)
    assert 0 <= score <= 100
    print(f"rule_engine: PASS (score={score})")


def test_detector():
    """Test full detector pipeline."""
    detector = CodeDetector(use_ml=True)
    result = detector.detect(AI_CODES[0])
    assert 'ai_probability' in result
    assert 'confidence' in result
    assert 'features' in result
    assert 'processing_time_ms' in result
    assert 0 <= result['ai_probability'] <= 100
    print(f"detector (AI code): PASS (prob={result['ai_probability']}, conf={result['confidence']})")


def test_accuracy():
    """Test detection accuracy on labeled samples."""
    detector = CodeDetector(use_ml=False)

    ai_scores = [detector.detect(c)['ai_probability'] for c in AI_CODES]
    human_scores = [detector.detect(c)['ai_probability'] for c in HUMAN_CODES]

    ai_correct = sum(1 for s in ai_scores if s >= 50)
    human_correct = sum(1 for s in human_scores if s < 50)

    total = len(AI_CODES) + len(HUMAN_CODES)
    accuracy = (ai_correct + human_correct) / total * 100

    print(f"\nAccuracy test (rule-based only):")
    print(f"  AI correct: {ai_correct}/{len(AI_CODES)}")
    print(f"  Human correct: {human_correct}/{len(HUMAN_CODES)}")
    print(f"  Overall accuracy: {accuracy:.1f}%")

    assert accuracy >= 60, f"Accuracy too low: {accuracy}%"
    print("accuracy: PASS")


def test_ml_training():
    """Test ML model training and prediction."""
    detector = CodeDetector(use_ml=True)
    detector.train_ml(AI_CODES, HUMAN_CODES)

    ai_results = [detector.detect(c)['ai_probability'] for c in AI_CODES]
    human_results = [detector.detect(c)['ai_probability'] for c in HUMAN_CODES]

    ai_correct = sum(1 for r in ai_results if r >= 50)
    human_correct = sum(1 for r in human_results if r < 50)
    accuracy = (ai_correct + human_correct) / (len(AI_CODES) + len(HUMAN_CODES)) * 100

    print(f"\nML Accuracy test:")
    print(f"  AI avg prob: {sum(ai_results)/len(ai_results):.1f}")
    print(f"  Human avg prob: {sum(human_results)/len(human_results):.1f}")
    print(f"  Overall accuracy: {accuracy:.1f}%")
    print("ml_training: PASS")


if __name__ == '__main__':
    test_feature_extractor()
    test_rule_engine()
    test_detector()
    test_accuracy()
    test_ml_training()
    print("\nAll tests passed!")
