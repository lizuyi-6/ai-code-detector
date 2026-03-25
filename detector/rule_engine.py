"""Rule-based AI probability engine."""


class RuleEngine:
    """Calculates AI probability from extracted features using weighted rules."""

    def __init__(self):
        # Weights tuned for maximum discrimination between AI and human code
        self.weights = {
            'naming_pattern_ai_score': 0.20,
            'error_handling_ratio': 0.10,
            'func_length_std': 0.10,
            'docstring_ratio': 0.25,
            'has_mixed_naming': 0.05,
            'has_magic_numbers': 0.10,
            'branch_coverage': 0.05,
            'indent_consistency': 0.15,
        }

    def calculate(self, features: dict) -> float:
        """
        Compute weighted AI probability score (0-100).
        """
        score = 0.0

        # 1. naming_pattern_ai_score: higher = more AI-like (long descriptive names)
        score += self.weights['naming_pattern_ai_score'] * features.get('naming_pattern_ai_score', 50)

        # 2. error_handling_ratio: presence of try/except/finally blocks
        ehr = features.get('error_handling_ratio', 0)
        ehr_score = min(ehr * 150, 100)  # 0.67+ ratio → max score
        score += self.weights['error_handling_ratio'] * ehr_score

        # 3. func_length_std: moderate uniformity (2-8) is AI-like
        std = features.get('func_length_std', 10)
        if 2 <= std <= 8:
            std_score = 90
        elif std < 2:
            std_score = 70  # too uniform
        elif std < 15:
            std_score = 60 - (std - 8) * 4
        else:
            std_score = 20
        score += self.weights['func_length_std'] * std_score

        # 4. docstring_ratio: very strong signal (0 docstrings = human)
        # Even 5% docstring is significant
        doc_ratio = features.get('docstring_ratio', 0)
        doc_score = min(doc_ratio * 500, 100)  # 20% docstrings → 100
        score += self.weights['docstring_ratio'] * doc_score

        # 5. has_mixed_naming: AI tends to be consistent, so False = AI signal
        if not features.get('has_mixed_naming', False):
            score += self.weights['has_mixed_naming'] * 70
        else:
            score += self.weights['has_mixed_naming'] * 30

        # 6. has_magic_numbers: True = human pragmatism (less AI)
        if features.get('has_magic_numbers', False):
            score += self.weights['has_magic_numbers'] * 20
        else:
            score += self.weights['has_magic_numbers'] * 80

        # 7. branch_coverage: moderate branching (0.2-0.5) is AI-typical
        bc = features.get('branch_coverage', 0)
        if 0.2 <= bc <= 0.5:
            bc_score = 80
        elif bc < 0.2:
            bc_score = bc * 300
        else:
            bc_score = max(20, 100 - (bc - 0.5) * 100)
        score += self.weights['branch_coverage'] * bc_score

        # 8. indent_consistency: high consistency → AI (AI uses consistent formatting)
        ic = features.get('indent_consistency', 0.5)
        ic_score = ic * 100
        score += self.weights['indent_consistency'] * ic_score

        return min(max(round(score, 1), 0), 100)
