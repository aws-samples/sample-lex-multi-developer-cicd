# Lex Emulator

## Overview

The Lex Emulator is a local testing tool that simulates Amazon Lex bot behavior without requiring actual AWS Lex API calls. This enables fast, cost-free, and repeatable testing during development.

## Purpose

When developing Lex bots, making changes and testing them can be slow and expensive if you need to deploy to AWS and make API calls for every test. The Lex Emulator solves this by:

- 🚀 **Fast Testing:** No AWS API latency - tests run locally in milliseconds
- 💰 **Zero Cost:** No AWS charges during development and testing
- 🔄 **Repeatable:** Consistent test results without external dependencies
- 🐛 **Easy Debugging:** Step through code locally with your IDE debugger
- 🧪 **Automated Testing:** Integrate with pytest for CI/CD pipelines

## How It Works

### 1. Bot Configuration Export

The emulator reads your Lex bot configuration from the `lex-export/` directory. This configuration is exported from AWS Lex using the `lexcli.py` tool:

```bash
python lexcli.py export <YOUR_ENV>
```

The export includes:
- Intent definitions
- Slot types and values
- Utterance patterns
- Conditional branching logic
- Dialog flow configurations

### 2. Local Simulation

When you query the emulator with text input, it:

1. **Matches utterances** to intents using fuzzy matching
2. **Extracts slot values** from the user input
3. **Calls your Lambda fulfillment function** locally
4. **Evaluates conditional expressions** to determine conversation flow
5. **Returns a Lex-compatible response** just like the real service

### 3. Integration with Tests

The emulator integrates seamlessly with your test suite:

```python
from lex_emulator import query_lex_emulator

# Query the emulator instead of AWS Lex
response = query_lex_emulator(
    text="I want to book a flight",
    session_id="test-session-123",
    session_attributes={}
)

# Assert on the response
assert response["sessionState"]["intent"]["name"] == "BookFlight"
```

## Developer Workflow

Here's how the Lex Emulator fits into your development workflow:

```
┌─────────────────────────────────────────────────────────────┐
│ 1. Modify Bot in AWS Lex Console                           │
│    - Add/update intents, slots, utterances                 │
│    - Configure conditional branching                        │
│    - Test manually in Lex console                          │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│ 2. Export Bot Configuration                                 │
│    $ python lexcli.py export <YOUR_ENV>                     │
│    - Downloads bot configuration from AWS                   │
│    - Saves to lex-export/ directory                         │
│    - Beautifies JSON for version control                    │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│ 3. Update Lambda Fulfillment Code                           │
│    - Modify intent handlers in lambdas/fulfillment_function/│
│    - Add business logic                                     │
│    - Update slot validation                                 │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│ 4. Run Local Tests with Emulator                            │
│    $ pytest tests/                                          │
│    - Emulator reads lex-export/ configuration               │
│    - Calls your Lambda function locally                     │
│    - Validates bot behavior                                 │
│    - No AWS API calls needed!                               │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│ 5. Commit Changes                                           │
│    $ git add lex-export/ lambdas/                           │
│    $ git commit -m "Add flight booking intent"              │
│    - Bot configuration and code versioned together          │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│ 6. CI/CD Pipeline                                           │
│    - Automated tests run with emulator                      │
│    - Fast feedback on pull requests                         │
│    - Deploy to AWS when tests pass                          │
└─────────────────────────────────────────────────────────────┘
```

## Key Components

### `lex_emulator.py`
Main emulator module that:
- Loads bot configuration from `lex-export/`
- Matches user input to intents using fuzzy matching
- Manages session state
- Calls Lambda fulfillment functions
- Handles dialog flow and conditional branching

### `evaluate_lex_conditional_expression.py`
Evaluates conditional expressions defined in your bot configuration. Lex supports conditional branching based on slot values:

**Example Conditional Expression:**
```
{age} >= "18" AND {country} = "USA"
```

**Supported Operators:**
- **Comparison:** `=`, `!=`, `<`, `<=`, `>`, `>=`
- **Boolean:** `AND`, `OR`, `NOT`
- **Slot References:** `{slotName}`

**Example Use Case:**
```
IF {age} >= "18" THEN route to AdultContent intent
ELSE route to GeneralContent intent
```

The emulator evaluates these expressions to determine the next step in the conversation flow, just like AWS Lex does.

### `emu_classes.py`
Data classes representing Lex entities:
- `IntentData`: Intent configuration and metadata
- `Slot`: Slot definitions and values
- `SlotType`: Slot type definitions
- `Utterance`: Sample utterances for intent matching

## Usage Example

### Basic Query

```python
from lex_emulator import query_lex_emulator

# Start a conversation
response = query_lex_emulator(
    text="I want to book a hotel",
    session_id="user-123",
    session_attributes={}
)

print(response["sessionState"]["intent"]["name"])
# Output: BookHotel

# Continue the conversation
response = query_lex_emulator(
    text="In Seattle",
    session_id="user-123",  # Same session
    session_attributes=response["sessionState"]["sessionAttributes"]
)

print(response["sessionState"]["intent"]["slots"]["city"])
# Output: {'value': {'interpretedValue': 'Seattle'}}
```

### Testing with Pytest

```python
# tests/test_book_hotel.py
from lex_emulator import query_lex_emulator

def test_book_hotel_intent():
    """Test that hotel booking intent is recognized"""
    response = query_lex_emulator(
        text="I need a hotel room",
        session_id="test-session",
        session_attributes={}
    )
    
    assert response["sessionState"]["intent"]["name"] == "BookHotel"
    assert response["sessionState"]["dialogAction"]["type"] == "ElicitSlot"

def test_hotel_city_slot():
    """Test that city slot is captured correctly"""
    response = query_lex_emulator(
        text="Book a hotel in New York",
        session_id="test-session",
        session_attributes={}
    )
    
    slots = response["sessionState"]["intent"]["slots"]
    assert slots["city"]["value"]["interpretedValue"] == "New York"
```

## Configuration

### Bot Export Location
The emulator expects bot configuration in:
```
lex-export/
├── BotExport.json           # Main bot configuration
├── Intent_BookHotel.json    # Intent definitions
├── Intent_BookFlight.json
├── SlotType_City.json       # Slot type definitions
└── ...
```

### Session Management
The emulator maintains session state in memory:
- Each `session_id` has its own conversation context
- Session attributes persist across turns
- Slot values are tracked per session

## Benefits for Development

### 1. Rapid Iteration
Make changes to your bot or Lambda code and test immediately without deploying to AWS.

### 2. Offline Development
Work on your bot even without internet connectivity.

### 3. Cost Savings
No AWS charges for development testing. Only pay for AWS resources when deploying.

### 4. Debugging
Set breakpoints in your Lambda fulfillment code and step through execution locally.

### 5. Automated Testing
Write comprehensive test suites that run in seconds, not minutes.

### 6. CI/CD Integration
Run tests in your CI/CD pipeline without AWS credentials or complex setup.

## Limitations

The emulator simulates Lex behavior but has some limitations:

- **Fuzzy Matching:** Uses fuzzy string matching instead of Lex's ML-based NLU
- **Simplified NLU:** May not match utterances exactly as AWS Lex would
- **No Voice:** Text-only, doesn't support voice interactions
- **Conditional Logic:** Supports basic conditionals but may not handle all edge cases
- **Session Timeout:** No automatic session expiration (managed in memory)

For production validation, always test against real AWS Lex after local development.

## Testing Best Practices

### 1. Keep Bot Export Updated
Always export your bot after making changes in the Lex console:
```bash
python lexcli.py export <YOUR_ENV>
```

### 2. Test Both Emulator and Real Lex
- Use emulator for rapid development and unit tests
- Use real Lex for integration tests and production validation

### 3. Version Control
Commit both bot configuration (`lex-export/`) and Lambda code together to keep them in sync.

### 4. Session IDs
Use unique session IDs for each test to avoid state pollution:
```python
import uuid

def test_my_intent():
    session_id = str(uuid.uuid4())
    response = query_lex_emulator(text="...", session_id=session_id)
```

### 5. Test Conditional Flows
Test all branches of conditional logic:
```python
def test_age_conditional_adult():
    """Test adult path when age >= 18"""
    response = query_lex_emulator(
        text="I am 25 years old",
        session_id="test-adult",
        session_attributes={}
    )
    # Assert adult intent is triggered
    
def test_age_conditional_minor():
    """Test minor path when age < 18"""
    response = query_lex_emulator(
        text="I am 15 years old",
        session_id="test-minor",
        session_attributes={}
    )
    # Assert minor intent is triggered
```

## Troubleshooting

### Emulator Not Finding Intent
**Problem:** Emulator returns unexpected intent or no match

**Solutions:**
1. Check that bot export is up to date: `python lexcli.py export <ENV>`
2. Verify utterance patterns in `lex-export/Intent_*.json`
3. Check fuzzy matching threshold in emulator configuration
4. Add more sample utterances to your intent

### Conditional Expression Errors
**Problem:** Conditional branching not working as expected

**Solutions:**
1. Verify expression syntax in `lex-export/Intent_*.json`
2. Check slot values are being set correctly
3. Ensure slot names in expression match actual slot names
4. Test expression evaluation separately

### Session State Issues
**Problem:** Session attributes or slots not persisting

**Solutions:**
1. Use consistent `session_id` across conversation turns
2. Pass `session_attributes` from previous response to next query
3. Check that Lambda function is updating session state correctly

## Additional Resources

- **Main README:** `../README.md` - Project overview and setup
- **Testing Guide:** `../tests/README.md` - Testing best practices
- **Lambda Functions:** `../lambdas/fulfillment_function/` - Fulfillment code
- **Bot Export:** `../lex-export/` - Bot configuration files

## Contributing

When modifying the emulator:

1. Ensure backward compatibility with existing tests
2. Add unit tests for new functionality
3. Update this README with new features
4. Test against real AWS Lex to validate behavior

## Support

For issues or questions:
- Check existing tests in `../tests/` for usage examples
- Review bot configuration in `../lex-export/`
- Consult the main project README for setup instructions
