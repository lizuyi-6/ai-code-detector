"""AI Code Detector - Core detection engine."""
import time
from typing import Optional

from .feature_extractor import CodeFeatureExtractor
from .rule_engine import RuleEngine
from .classifier import CodeClassifier


class CodeDetector:
    """
    Unified detector combining feature extraction, rule engine, and ML classification.
    """

    # Feature display metadata
    # scale: multiplier for display score (e.g. 0-1 range features use *100)
    FEATURE_META = {
        'naming_pattern_ai_score': {'label': 'AI命名模式', 'higher': True, 'scale': 1},
        'error_handling_ratio': {'label': '错误处理完善度', 'higher': True, 'scale': 100},
        'func_length_std': {'label': '函数长度均匀度', 'higher': False, 'scale': 1},
        'docstring_ratio': {'label': '文档注释密度', 'higher': True, 'scale': 100},
        'has_mixed_naming': {'label': '混用命名风格', 'higher': True, 'scale': 1},
        'has_magic_numbers': {'label': '含魔法数字', 'higher': True, 'scale': 1},
        'branch_coverage': {'label': '分支覆盖完整度', 'higher': True, 'scale': 100},
        'avg_var_name_length': {'label': '平均变量名长度', 'higher': True, 'scale': 1},
        'var_name_entropy': {'label': '命名多样性', 'higher': True, 'scale': 1},
        'indent_consistency': {'label': '缩进一致性', 'higher': True, 'scale': 100},
    }

    def __init__(self, use_ml: bool = True):
        self.feature_extractor = CodeFeatureExtractor()
        self.rule_engine = RuleEngine()
        self.classifier: Optional[CodeClassifier] = CodeClassifier() if use_ml else None
        self._ml_trained = False

    def train_ml(self, ai_codes: list, human_codes: list):
        """Train the ML classifier with sample data."""
        if self.classifier is None:
            return
        X = ai_codes + human_codes
        y = [1] * len(ai_codes) + [0] * len(human_codes)
        self.classifier.train(X, y)
        self._ml_trained = True

    def detect(self, code: str, language: str = 'auto') -> dict:
        """
        Detect AI-generated code.
        Returns a dict with ai_probability, confidence, features, processing_time_ms, language.
        """
        start = time.time()

        # Extract features
        features = self.feature_extractor.extract(code, language)

        # Rule-based score
        rule_score = self.rule_engine.calculate(features)

        # ML score (if trained)
        ml_score = None
        if self._ml_trained and self.classifier is not None:
            features['_raw_code'] = code
            ml_score = self.classifier.predict_proba(features)

        # Combine scores
        if ml_score is not None:
            ai_probability = round(rule_score * 0.6 + ml_score * 0.4)
        else:
            ai_probability = round(rule_score)

        # Confidence level
        ai_prob = ai_probability / 100.0
        spread = abs(rule_score - (ml_score or rule_score)) / 100.0
        if ai_prob > 0.8 or ai_prob < 0.2 or spread < 0.05:
            confidence = 'high'
        elif ai_prob > 0.6 or ai_prob < 0.4:
            confidence = 'medium'
        else:
            confidence = 'low'

        # Build feature list
        feature_list = []
        for key, meta in self.FEATURE_META.items():
            if key in features:
                val = features[key]
                if isinstance(val, bool):
                    score = 100 if val else 0
                else:
                    scale = meta.get('scale', 1)
                    score = int(min(val * scale, 100))
                level = 'high' if (meta['higher'] and score > 60) or (not meta['higher'] and score < 40) else \
                        'medium' if 40 <= score <= 60 else 'low'
                feature_list.append({
                    'name': meta['label'],
                    'score': score,
                    'level': level,
                })

        elapsed_ms = int((time.time() - start) * 1000)

        return {
            'ai_probability': ai_probability,
            'confidence': confidence,
            'features': feature_list,
            'processing_time_ms': elapsed_ms,
            'language': language if language != 'auto' else features.get('_detected_lang', 'unknown'),
            '_rule_score': rule_score,
            '_ml_score': ml_score,
        }


# Demo entry point
def demo():
    """Run demonstration with sample AI and human code."""
    from dataset.sample_data import AI_CODES, HUMAN_CODES

    detector = CodeDetector(use_ml=True)
    detector.train_ml(AI_CODES, HUMAN_CODES)

    print("=" * 60)
    print("AI Code Detector - Demo")
    print("=" * 60)

    print("\n--- AI-Generated Code Samples ---")
    for i, code in enumerate(AI_CODES, 1):
        result = detector.detect(code)
        print(f"\nSample {i}: AI概率={result['ai_probability']}% "
              f"({result['confidence']}) | {result['processing_time_ms']}ms")
        for f in result['features']:
            marker = "▲" if f['level'] == 'high' else "▼" if f['level'] == 'low' else "●"
            print(f"  {marker} {f['name']}: {f['score']}")

    print("\n--- Human-Written Code Samples ---")
    for i, code in enumerate(HUMAN_CODES, 1):
        result = detector.detect(code)
        print(f"\nSample {i}: AI概率={result['ai_probability']}% "
              f"({result['confidence']}) | {result['processing_time_ms']}ms")
        for f in result['features']:
            marker = "▲" if f['level'] == 'high' else "▼" if f['level'] == 'low' else "●"
            print(f"  {marker} {f['name']}: {f['score']}")

    # Quick accuracy estimate
    ai_results = [detector.detect(c)['ai_probability'] for c in AI_CODES]
    human_results = [detector.detect(c)['ai_probability'] for c in HUMAN_CODES]
    ai_correct = sum(1 for r in ai_results if r >= 50)
    human_correct = sum(1 for r in human_results if r < 50)
    print(f"\n--- Quick Accuracy Estimate ---")
    print(f"AI samples: {ai_correct}/{len(AI_CODES)} correctly identified "
          f"(avg prob: {sum(ai_results)/len(ai_results):.1f})")
    print(f"Human samples: {human_correct}/{len(HUMAN_CODES)} correctly identified "
          f"(avg prob: {sum(human_results)/len(human_results):.1f})")
    overall = (ai_correct + human_correct) / (len(AI_CODES) + len(HUMAN_CODES)) * 100
    print(f"Overall: {(ai_correct+human_correct)}/{len(AI_CODES)+len(HUMAN_CODES)} = {overall:.1f}%")
