FROM python:3.11-alpine

# Install git for diff scanning and bash for entrypoint
RUN apk add --no-cache git bash

# Copy the scanner logic into the container
COPY llm_firewall.py /llm_firewall.py
COPY entrypoint.sh /entrypoint.sh

# Grant execution rights
RUN chmod +x /entrypoint.sh

# Execute the entrypoint
ENTRYPOINT ["/entrypoint.sh"]
