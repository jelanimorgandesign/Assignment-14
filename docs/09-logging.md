# Logging System Documentation

## Overview

This application uses a comprehensive structured logging system with automatic log rotation to track all important events, errors, and user activities.

## Features

- **Rotating File Logs**: Automatic log rotation when files reach 10MB (configurable)
- **Multiple Log Levels**: DEBUG, INFO, WARNING, ERROR, CRITICAL
- **Structured Format**: Timestamp, module name, log level, file/line, and message
- **Console & File Output**: Logs appear in both terminal and files
- **Automatic Cleanup**: Keeps only the last 5 log files (configurable)

## Configuration

Logging settings are defined in `app/core/config.py`:

```python
LOG_LEVEL: str = "INFO"              # Minimum log level
LOG_FILE: str = "logs/app.log"       # Log file path
LOG_MAX_BYTES: int = 10485760        # 10MB per file
LOG_BACKUP_COUNT: int = 5            # Keep 5 backup files
```

## Log Files

Logs are stored in the `logs/` directory:
- `app.log` - Current log file
- `app.log.1` - Previous log file (most recent backup)
- `app.log.2` - Older backup
- ...up to `app.log.5`

## Log Levels

| Level | Usage | Example |
|-------|-------|---------|
| **DEBUG** | Development details | Function calls, variable values |
| **INFO** | Normal operations | User login, calculation created |
| **WARNING** | Unexpected but handled | Failed login attempt, invalid input |
| **ERROR** | Operation failed | Database error, API call failed |
| **CRITICAL** | System-level failure | Database unavailable, startup failed |

## What Gets Logged

### Startup Events
- Application initialization
- Database table creation
- Configuration loading

### Authentication
- User registration attempts (success/failure)
- Login attempts (success/failure)
- Token creation and verification
- Inactive user access attempts
- Token expiration and revocation

### Calculations (BREAD Operations)
- Browse: Number of calculations retrieved
- Read: Specific calculation access
- Edit: Updates with old and new values
- Add: New calculation creation with result
- Delete: Calculation removal

### Errors
- Invalid input data
- Database connection issues
- Authentication failures
- Calculation errors (e.g., division by zero)

## Log Format

```
2025-12-09 14:32:15,123 - app.main - INFO - [main.py:245] - User logged in successfully: user_id=550e8400-e29b-41d4-a716-446655440000, username=john_doe
```

**Components:**
1. `2025-12-09 14:32:15,123` - Timestamp with milliseconds
2. `app.main` - Logger name (module)
3. `INFO` - Log level
4. `[main.py:245]` - Source file and line number
5. Message with contextual information

## Usage Examples

### In Your Code

```python
from app.core.logging_config import get_logger

logger = get_logger(__name__)

# Different log levels
logger.debug("Detailed debugging information")
logger.info("Normal operation completed")
logger.warning("Something unexpected happened")
logger.error("Operation failed")
logger.critical("System is unusable")

# With exception details
try:
    risky_operation()
except Exception as e:
    logger.exception("Operation failed with exception")
    # Automatically includes stack trace
```

### Viewing Logs

**Real-time monitoring:**
```bash
tail -f logs/app.log
```

**Search for errors:**
```bash
grep ERROR logs/app.log
```

**View specific user activity:**
```bash
grep "user_id=550e8400" logs/app.log
```

**Count log levels:**
```bash
grep -c "ERROR" logs/app.log
```

## Production Recommendations

### Change Log Level
For production, set `LOG_LEVEL=WARNING` or `LOG_LEVEL=ERROR` to reduce log volume:

```bash
# In .env file
LOG_LEVEL=WARNING
```

### Log Aggregation
Consider using log aggregation services:
- **Datadog**: Real-time log analysis
- **Splunk**: Enterprise log management
- **ELK Stack**: Elasticsearch, Logstash, Kibana
- **CloudWatch**: For AWS deployments

### Sensitive Data
The logging system is configured to log user IDs and usernames but **never logs**:
- Passwords (plain or hashed)
- JWT tokens
- Personal identification numbers
- Credit card information

### Monitoring & Alerts
Set up alerts for:
- Multiple ERROR logs in short time
- CRITICAL level logs (immediate notification)
- Failed login patterns (potential attacks)
- Database connection failures

## Security Notes

1. **Log Rotation**: Prevents disk space exhaustion
2. **No Sensitive Data**: Never log passwords or tokens
3. **Audit Trail**: All user actions are logged with user_id
4. **File Permissions**: Ensure log files have appropriate permissions
5. **Log Retention**: Configure backup_count based on compliance needs

## Troubleshooting

### Logs Not Appearing
1. Check `LOG_LEVEL` setting - might be filtering messages
2. Verify `logs/` directory exists and is writable
3. Check file permissions

### Disk Space Issues
1. Reduce `LOG_BACKUP_COUNT`
2. Decrease `LOG_MAX_BYTES`
3. Increase `LOG_LEVEL` to reduce volume

### Performance Impact
Logging has minimal performance impact, but if needed:
1. Use asynchronous logging handlers
2. Increase `LOG_LEVEL` to reduce writes
3. Use dedicated logging servers

## Environment Variables

Override defaults via environment variables:

```bash
LOG_LEVEL=DEBUG
LOG_FILE=logs/custom.log
LOG_MAX_BYTES=5242880      # 5MB
LOG_BACKUP_COUNT=10        # Keep 10 backups
```
