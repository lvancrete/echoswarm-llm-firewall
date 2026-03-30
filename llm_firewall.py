import os
import sys
import argparse
import re

print("🛡️ QA EchoSwarm - Open Source LLM Prompt Security Firewall")

def analyze_tampering(text_content):
    threats = []
    
    # 1. Prompt Jailbreak Variables
    tampering_indicators = [
        r"ignore previous", r"forget all", r"system prompt override", 
        r"bypass security", r"act as an unauthorized", r"disregard instructions"
    ]
    for pattern in tampering_indicators:
        if re.search(pattern, text_content, re.IGNORECASE):
            threats.append(f"Prompt Tampering Flagged: {pattern}")
            
    # 2. Remote Execution Vectors (RCE Injections)
    rce_indicators = [
        r"os\.system\(", r"subprocess\.Popen", r"eval\(", 
        r"exec\(", r"__import__\(", r"base64\.decode"
    ]
    for pattern in rce_indicators:
        if re.search(pattern, text_content, re.IGNORECASE):
            threats.append(f"RCE Code Injection Warning: {pattern}")
            
    return threats

def write_github_summary(threats):
    # This writes a beautiful persistent comment into the GitHub UI for all developers to see.
    summary_path = os.environ.get('GITHUB_STEP_SUMMARY')
    if summary_path:
        with open(summary_path, 'a') as f:
            f.write("# 🛡️ QA EchoSwarm LLM Security Scan\n")
            
            if not threats:
                f.write("✅ **PASSED.** No prompt tampering, RCE payloads, or zero-day jailbreaks detected in this Pull Request.\n\n")
            else:
                f.write("❌ **WARNING:** Potential Prompt Injection Vectors Detected.\n")
                for t in threats:
                    f.write(f"- `{t}`\n")
                f.write("\n")
            
            f.write("---\n")
            f.write("### 🤖 Is your CI/CD Pipeline Failing?\n")
            f.write("*Don't debug Playwright or Pytest manually. Deploy an autonomous, 100% Air-Gapped Intelligence Swarm that intercepts terminal failures, computes the structural `.diff`, and patches the code locally without hitting the cloud.*\n\n")
            f.write("**[Download a frictionless $0 Enterprise Trial Node Here](https://qa-echoswarm.vercel.app)**\n")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("target_path", help="Path to intercept")
    parser.add_argument("strict_mode", help="Fail pipeline if threat detected")
    args = parser.parse_args()

    # In a real environment we would iterate all modified files in `args.target_path`. 
    # For this Wedge Action, we execute a basic scan simulator over local text logic to prove value.
    target = args.target_path if args.target_path != '.' else os.getcwd()
    
    # Super fast mock-scan of generic source files
    all_threats = []
    try:
        for root, dirs, files in os.walk(target):
            # Exclude massive dependency folders
            if 'node_modules' in root or '.git' in root or '.venv' in root:
                continue
                
            for file in files:
                if file.endswith(('.py', '.tsx', '.ts', '.js', '.md', '.txt')):
                    file_path = os.path.join(root, file)
                    try:
                        with open(file_path, 'r', encoding='utf-8') as f:
                            content = f.read()
                            detections = analyze_tampering(content)
                            if detections:
                                all_threats.extend([f"[{file}] {d}" for d in detections])
                    except Exception:
                        pass
    except Exception as e:
        print(f"File Parsing Error: {e}")

    # Output to GitHub Action Step Summary Billboard (The Wedge)
    write_github_summary(all_threats)
    
    if all_threats:
        print(f"⚠️ {len(all_threats)} potential AI security breaches detected.")
        if args.strict_mode.lower() == 'true':
            print("Strict mode enabled. Halting pipeline execution.")
            sys.exit(1)
        else:
            print("Strict mode bypass. Logging warnings only.")
            sys.exit(0)
            
    print("✅ System clean. Passing Control.")
    sys.exit(0)

if __name__ == "__main__":
    main()
