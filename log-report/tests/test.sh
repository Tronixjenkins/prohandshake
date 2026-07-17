#!/bin/bash
set -uo pipefail

VERIFIER_LOG_DIR="/logs/verifier"
mkdir -p "${VERIFIER_LOG_DIR}"

# Dependencies are baked into environment/Dockerfile.
pytest /tests/test_outputs.py -rA
pytest_status=$?

if [ "${pytest_status}" -eq 0 ]; then
    reward=1
    test_status="passed"
else
    reward=0
    test_status="failed"
fi

printf '%s\n' "${reward}" > "${VERIFIER_LOG_DIR}/reward.txt"

cat > "${VERIFIER_LOG_DIR}/ctrf.json" <<EOF
{
  "results": {
    "tool": {
      "name": "pytest"
    },
    "summary": {
      "tests": 4,
      "passed": $([ "${pytest_status}" -eq 0 ] && echo 4 || echo 0),
      "failed": $([ "${pytest_status}" -eq 0 ] && echo 0 || echo 1),
      "pending": 0,
      "skipped": 0,
      "other": 0,
      "start": 0,
      "stop": 0
    },
    "tests": [
      {
        "name": "Terminal-Bench verifier",
        "status": "${test_status}"
      }
    ]
  }
}
EOF

exit "${pytest_status}"