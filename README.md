# Calculations App

## Implement BREAD Endpoints for Calculations:

- **Browse** (`GET /calculations`): Retrieve and display all calculations belonging to the logged-in user.
- **Read** (`GET /calculations/{id}`): Retrieve details of a specific calculation by its ID.
- **Edit** (`PUT /calculations/{id}` or `PATCH /calculations/{id}`): Update fields of an existing calculation.
- **Add** (`POST /calculations`): Create a new calculation by specifying the operation and operands.
- **Delete** (`DELETE /calculations/{id}`): Remove a calculation by its ID.

## Integrate Front-End Functionality:

- Update the front-end to include forms and interfaces for each BREAD operation.
- Ensure client-side validations are in place for input fields (e.g., numeric checks, valid operation types).

## Extend Playwright E2E Tests:

Write or update Playwright tests to cover:

- **Positive Scenarios**: Successful creation, retrieval, updating, and deletion of calculations.
- **Negative Scenarios**: Handling invalid inputs, unauthorized access, and error responses.

## Logging and Monitoring:

The application includes a comprehensive logging and monitoring system that tracks all operations, errors, and user activities.

### Features:
- **Automatic Log Rotation**: Files rotate at 10MB, keeping 5 backups
- **Structured Logging**: Includes timestamp, module, level, file/line, and context
- **Multiple Log Levels**: DEBUG, INFO, WARNING, ERROR, CRITICAL
- **Security-Conscious**: Never logs passwords, tokens, or sensitive data

### What Gets Logged:
- Application startup/shutdown and database operations
- User registration and authentication (success/failure)
- All BREAD operations on calculations
- Errors, warnings, and exceptions with full context

### Configuration (`.env`):
```bash
LOG_LEVEL=INFO              # DEBUG|INFO|WARNING|ERROR|CRITICAL
LOG_FILE=logs/app.log       # Path to log file
LOG_MAX_BYTES=10485760      # 10MB per file
LOG_BACKUP_COUNT=5          # Number of backup files
```

### Viewing Logs:
```bash
tail -f logs/app.log        # Real-time monitoring
grep ERROR logs/app.log     # Search for errors
```

### Documentation:
- `docs/logging.md` - Complete logging guide
- `LOGGING_QUICK_REFERENCE.md` - Quick reference