"""Code feature extraction module."""
import re
import math
from collections import Counter


class CodeFeatureExtractor:
    """Extracts statistical and stylistic features from source code."""

    # AI-typical naming patterns (well-structured, descriptive)
    AI_VAR_PATTERNS = [
        r'^[a-z]+_[a-z]+$',           # snake_case (common in AI)
        r'^[a-z]+_[a-z]+_[a-z]+$',    # long_snake_case
        r'^(tmp|temp|var|data|result|output|input|value|num|count|index|id|user|record|sequence)$',  # generic but common in AI
        r'^[a-z][a-z0-9]*[A-Z][a-zA-Z0-9]*$',  # camelCase
        r'^[a-z]+[a-z0-9]*$',          # lowercase alphanumeric
    ]

    # Human patterns (quirky, short, inconsistent)
    HUMAN_PATTERNS = [
        r'^[A-Z][a-zA-Z]+$',          # CamelCase class-like
        r'^[a-z]{1,2}$',              # very short (x, y, i, j, n)
        r'^_',                         # leading underscore
        r'[0-9]+$',                    # trailing numbers
        r'^[A-Z][A-Z0-9_]+$',         # ALL_CAPS constants
    ]

    def extract(self, code: str, language: str = 'auto') -> dict:
        """Extract features from source code."""
        lang = self._detect_language(code) if language == 'auto' else language

        # Tokenize
        variables = self._extract_variables(code, lang)
        functions = self._extract_functions(code, lang)
        comments = self._extract_comments(code, lang)
        docstrings = self._extract_docstrings(code, lang)

        total_lines = max(len(code.splitlines()), 1)

        # Basic stats
        avg_var_name_length = self._avg_var_name_length(variables)
        var_name_entropy = self._var_name_entropy(variables)
        has_mixed_naming = self._has_mixed_naming(variables)
        avg_func_length, func_length_std = self._func_length_stats(functions)
        # Count total lines that are inside docstrings
        docstring_line_count = sum(m.count('\n') + 1 for m in docstrings)
        docstring_ratio = docstring_line_count / total_lines
        comment_ratio = len(comments) / total_lines
        indent_consistency = self._indent_consistency(code)
        error_handling_ratio = self._error_handling_ratio(code, lang)
        has_magic_numbers = self._has_magic_numbers(code)
        branch_coverage = self._branch_coverage(code, lang)
        naming_pattern_ai_score = self._naming_pattern_ai_score(variables)

        return {
            'avg_var_name_length': round(avg_var_name_length, 3),
            'var_name_entropy': round(var_name_entropy, 3),
            'has_mixed_naming': has_mixed_naming,
            'avg_func_length': round(avg_func_length, 1),
            'func_length_std': round(func_length_std, 1),
            'docstring_ratio': round(docstring_ratio, 3),
            'comment_ratio': round(comment_ratio, 3),
            'indent_consistency': round(indent_consistency, 3),
            'error_handling_ratio': round(error_handling_ratio, 3),
            'has_magic_numbers': has_magic_numbers,
            'branch_coverage': round(branch_coverage, 3),
            'naming_pattern_ai_score': round(naming_pattern_ai_score, 1),
        }

    def _detect_language(self, code: str) -> str:
        """Detect programming language from code content."""
        code_lower = code.lower()
        scores = {
            'python': 0,
            'javascript': 0,
            'java': 0,
            'c': 0,
            'go': 0,
            'rust': 0,
        }
        if 'def ' in code and ':' in code: scores['python'] += 3
        if 'import ' in code and 'from ' in code: scores['python'] += 2
        if 'self.' in code: scores['python'] += 2
        if 'print(' in code: scores['python'] += 1
        if 'function ' in code or '=>' in code or 'const ' in code: scores['javascript'] += 2
        if 'let ' in code or 'var ' in code: scores['javascript'] += 1
        if 'public static void main' in code: scores['java'] += 3
        if 'System.out' in code: scores['java'] += 2
        if '#include' in code: scores['c'] += 3
        if 'func ' in code and '{' in code: scores['go'] += 2
        if 'fn ' in code and '->' in code: scores['rust'] += 3
        if 'println!' in code: scores['rust'] += 2
        return max(scores, key=scores.get) if max(scores.values()) > 0 else 'python'

    def _extract_variables(self, code: str, lang: str) -> list:
        """Extract variable names from code."""
        if lang == 'python':
            pattern = r'\b([a-zA-Z_][a-zA-Z0-9_]*)\s*='
            assigns = re.findall(pattern, code)
            return assigns
        elif lang in ('javascript', 'java'):
            pattern = r'\b(?:const|let|var|int|String|bool|float|double|var)\s+([a-zA-Z_][a-zA-Z0-9_]*)\s*='
            return re.findall(pattern, code)
        else:
            pattern = r'\b([a-zA-Z_][a-zA-Z0-9_]*)\s*='
            return re.findall(pattern, code)

    def _extract_functions(self, code: str, lang: str) -> list:
        """Extract function bodies and return their line counts."""
        if lang == 'python':
            pattern = r'def\s+(\w+).*?:(.*?)(?=\ndef\s|\nclass\s|\Z)'
            matches = re.findall(pattern, code, re.DOTALL)
            return [len(m[1].splitlines()) for m in matches]
        elif lang == 'javascript':
            pattern = r'function\s+(\w+).*?\{(.*?)\}(?=\s*function|\s*$)'
            matches = re.findall(pattern, code, re.DOTALL)
            return [len(m[1].splitlines()) for m in matches]
        else:
            pattern = r'(?:void|int|string|bool|float|auto)\s+\w+\s*\([^)]*\)\s*\{(.*?)\}'
            matches = re.findall(pattern, code, re.DOTALL)
            return [len(m.splitlines()) for m in matches]

    def _extract_comments(self, code: str, lang: str) -> list:
        """Extract comment lines."""
        lines = code.splitlines()
        comments = []
        if lang == 'python':
            for line in lines:
                stripped = line.strip()
                if stripped.startswith('#'):
                    comments.append(line)
        else:
            for line in lines:
                stripped = line.strip()
                if stripped.startswith('//') or stripped.startswith('/*') or stripped.startswith('*'):
                    comments.append(line)
        return comments

    def _extract_docstrings(self, code: str, lang: str) -> list:
        """Extract docstring content."""
        if lang == 'python':
            pattern = r'"""(.*?)"""'
            matches = re.findall(pattern, code, re.DOTALL)
            # Return the content, not the count — caller will count lines
            return [m for m in matches if m.strip()]
        return []

    def _avg_var_name_length(self, variables: list) -> float:
        if not variables:
            return 0.0
        return sum(len(v) for v in variables) / len(variables)

    def _var_name_entropy(self, variables: list) -> float:
        """Calculate Shannon entropy of variable name character distribution."""
        if not variables:
            return 0.0
        all_chars = ''.join(variables)
        if not all_chars:
            return 0.0
        counter = Counter(all_chars)
        total = len(all_chars)
        entropy = 0.0
        for count in counter.values():
            p = count / total
            if p > 0:
                entropy -= p * math.log2(p)
        return entropy

    def _has_mixed_naming(self, variables: list) -> bool:
        """Check if both camelCase and snake_case are used."""
        if len(variables) < 2:
            return False
        has_camel = any(re.search(r'[a-z][A-Z]', v) for v in variables)
        has_snake = any('_' in v for v in variables)
        return has_camel and has_snake

    def _func_length_stats(self, func_lengths: list) -> tuple:
        """Return (avg_length, std_dev). Low std dev = more uniform = AI-like."""
        if not func_lengths:
            return 0.0, 0.0
        avg = sum(func_lengths) / len(func_lengths)
        variance = sum((l - avg) ** 2 for l in func_lengths) / len(func_lengths)
        std = math.sqrt(variance)
        return avg, std

    def _indent_consistency(self, code: str) -> float:
        """Measure indent consistency. AI code typically uses consistent indentation."""
        lines = code.splitlines()
        indents = []
        for line in lines:
            if line.strip():
                match = re.match(r'^(\s+)', line)
                if match:
                    indents.append(len(match.group(1)))
        if len(indents) < 2:
            return 1.0
        counter = Counter(indents)
        most_common_count = counter.most_common(1)[0][1]
        return most_common_count / len(indents)

    def _error_handling_ratio(self, code: str, lang: str) -> float:
        """Ratio of try/except (or equivalent) blocks to total blocks."""
        lines = [l.strip() for l in code.splitlines() if l.strip()]
        if not lines:
            return 0.0
        if lang == 'python':
            try_blocks = len(re.findall(r'\btry\s*:', code))
            handler_blocks = len(re.findall(r'\bexcept\b', code))
            error_keywords = len(re.findall(r'\b(raise|assert)\s+', code))
        elif lang in ('javascript', 'java'):
            try_blocks = len(re.findall(r'\btry\s*\{', code))
            handler_blocks = len(re.findall(r'\b(catch|finally)\s*[\{\(]', code))
            error_keywords = len(re.findall(r'\bthrow\s+', code))
        else:
            try_blocks = len(re.findall(r'\btry\s*\{', code))
            handler_blocks = len(re.findall(r'\b(catch|finally)\s*[\{\(]', code))
            error_keywords = len(re.findall(r'\bthrow\s+', code))
        return min((try_blocks + handler_blocks + error_keywords) / max(len(lines) / 5, 1), 1.0)

    def _has_magic_numbers(self, code: str) -> bool:
        """Check for magic numbers (unexplained numeric literals)."""
        number_pattern = r'(?<![.\w])(\d{2,})(?![.\w])'
        numbers = re.findall(number_pattern, code)
        if not numbers:
            return False
        # Exclude common acceptable numbers
        excluded = {'10', '100', '1000', '3600', '24', '12', '30', '365'}
        return any(n not in excluded for n in numbers)

    def _branch_coverage(self, code: str, lang: str) -> float:
        """Estimate branch coverage from if/switch statements vs total statements."""
        lines = [l.strip() for l in code.splitlines() if l.strip() and not l.strip().startswith(('#', '//'))]
        if not lines:
            return 0.0
        if lang == 'python':
            branches = len(re.findall(r'\b(if|elif|else|for|while|try|except)\b', code))
        else:
            branches = len(re.findall(r'\b(if|else|case|for|while|switch|try|catch)\b', code))
        return min(branches / max(len(lines), 1) * 1.5, 1.0)

    def _naming_pattern_ai_score(self, variables: list) -> float:
        """Score how much variable naming matches AI patterns (0-100)."""
        if not variables:
            return 50.0
        ai_hits = sum(1 for v in variables if any(re.match(p, v) for p in self.AI_VAR_PATTERNS))
        human_hits = sum(1 for v in variables if any(re.match(p, v) for p in self.HUMAN_PATTERNS))
        # AI score: ratio of AI matches minus human matches
        net_score = (ai_hits - human_hits * 0.5) / len(variables)
        # Also consider average length (AI tends to use longer descriptive names)
        avg_len = sum(len(v) for v in variables) / len(variables)
        length_bonus = min((avg_len - 3) * 8, 30)  # bonus for avg len > 3
        score = (net_score * 70) + length_bonus + 20  # base of 20
        return min(max(score, 0), 100)
