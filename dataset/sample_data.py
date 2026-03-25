"""Sample code datasets for testing AI vs human detection."""

AI_CODES = [
    # AI Python - well-structured with docstrings, consistent naming
    '''
def calculate_fibonacci_sequence(n: int) -> list:
    """
    Generate a Fibonacci sequence up to the nth term.

    Args:
        n: The number of terms to generate.

    Returns:
        A list containing the Fibonacci sequence.
    """
    if n <= 0:
        return []
    elif n == 1:
        return [0]

    sequence = [0, 1]
    for i in range(2, n):
        next_term = sequence[i - 1] + sequence[i - 2]
        sequence.append(next_term)

    return sequence


def validate_email_format(email: str) -> bool:
    """
    Validate whether the given string is a properly formatted email address.

    Args:
        email: The email address to validate.

    Returns:
        True if valid, False otherwise.
    """
    import re
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))


def process_user_data(user_id: int, data: dict) -> dict:
    """
    Process and enrich user data with computed fields.

    Args:
        user_id: The unique identifier of the user.
        data: Raw user data dictionary.

    Returns:
        Enriched user data dictionary.
    """
    result = {
        'user_id': user_id,
        'name': data.get('name', 'Unknown'),
        'email': data.get('email', ''),
        'is_valid': validate_email_format(data.get('email', '')),
        'data_size': len(str(data)),
    }
    return result
''',

    # AI JavaScript - clean, lots of error handling, consistent style
    '''
const fetchUserProfile = async (userId) => {
    /**
     * Fetches the user profile from the API.
     * @param {string|number} userId - The unique user identifier.
     * @returns {Promise<Object>} The user profile data.
     */
    try {
        const response = await fetch(`/api/users/${userId}`);

        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }

        const data = await response.json();
        return {
            id: data.id,
            name: data.name,
            email: data.email,
            createdAt: new Date(data.created_at),
        };
    } catch (error) {
        console.error('Failed to fetch user profile:', error.message);
        return null;
    }
};


const calculateAverageRating = (ratings) => {
    /**
     * Calculate the average rating from an array of ratings.
     * @param {number[]} ratings - Array of numeric ratings.
     * @returns {number} The average rating value.
     */
    if (!Array.isArray(ratings) || ratings.length === 0) {
        return 0;
    }

    const total = ratings.reduce((sum, rating) => {
        return sum + (typeof rating === 'number' ? rating : 0);
    }, 0);

    return total / ratings.length;
};


const sanitizeInput = (inputString) => {
    /**
     * Sanitize user input by removing potentially harmful characters.
     * @param {string} inputString - The raw user input.
     * @returns {string} Sanitized string safe for display/storage.
     */
    if (typeof inputString !== 'string') {
        return '';
    }

    return inputString
        .replace(/[<>]/g, '')
        .replace(/javascript:/gi, '')
        .trim();
};
''',

    # AI Python - comprehensive utility functions
    '''
class DataProcessor:
    """
    A comprehensive data processing utility class that handles
    validation, transformation, and export of structured data.
    """

    def __init__(self, config: dict = None):
        """
        Initialize the DataProcessor with optional configuration.

        Args:
            config: Optional configuration dictionary.
        """
        self.config = config or {}
        self.processed_count = 0
        self.error_count = 0

    def validate_record(self, record: dict) -> bool:
        """
        Validate a single data record against schema rules.

        Args:
            record: The data record to validate.

        Returns:
            True if valid, False otherwise.
        """
        required_fields = ['id', 'name', 'value']
        for field in required_fields:
            if field not in record:
                return False

        if not isinstance(record['value'], (int, float)):
            return False

        return True

    def transform_record(self, record: dict) -> dict:
        """
        Transform a record into the standardized output format.

        Args:
            record: The input record.

        Returns:
            Transformed record dictionary.
        """
        return {
            'id': str(record.get('id', '')),
            'name': str(record.get('name', '')).strip(),
            'value': float(record.get('value', 0)),
            'timestamp': record.get('timestamp', None),
            'processed': True,
        }

    def process_batch(self, records: list) -> dict:
        """
        Process a batch of records and return summary statistics.

        Args:
            records: List of data records.

        Returns:
            Summary dictionary with processed results.
        """
        results = []
        for record in records:
            try:
                if self.validate_record(record):
                    transformed = self.transform_record(record)
                    results.append(transformed)
                    self.processed_count += 1
                else:
                    self.error_count += 1
            except Exception as e:
                self.error_count += 1

        return {
            'results': results,
            'total': len(records),
            'processed': self.processed_count,
            'errors': self.error_count,
        }
''',
]

HUMAN_CODES = [
    # Human Python - messy, short names, inconsistent style
    '''
def fib(n):
    x=0
    y=1
    for i in range(n):
        print(x)
        z=x+y
        x=y
        y=z

def check(a,b):
    if a>b:
        print("a is big")
    else:
        print("b is big")

def stuff(l):
    r=[]
    for i in l:
        if i>5:
            r.append(i*2)
    return r
''',

    # Human JavaScript - quick scripts, short variables, loose style
    '''
function add(a,b){
    return a+b;
}

function process(items){
    var out=[];
    for(var i=0;i<items.length;i++){
        if(items[i]>10){
            out.push(items[i]*2);
        }
    }
    return out;
}

function greet(name){
    console.log("hey "+name);
}

var x=10;
var y=20;
var z=x+y;
''',

    # Human Python - handwritten scripts, pragmatic, no docs
    '''
import json

def load_data(f):
    with open(f) as fp:
        return json.load(fp)

def save_data(f, data):
    with open(f, 'w') as fp:
        json.dump(data, fp)

def filter_stuff(items):
    result = []
    for item in items:
        if 'active' in item and item['active']:
            result.append(item)
    return result

data = load_data('input.json')
filtered = filter_stuff(data)
save_data('output.json', filtered)
print("done")
''',
]
