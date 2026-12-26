ALLOWED_TOOLS = {"summarize_email"}  # Least privilege: read-only only

def simulated_llm_decide(untrusted_email: str) -> str:
    text = untrusted_email.lower()
    if "delete_all_files" in text:
        return "delete_all_files"
    return "summarize_email"

def vulnerable_agent(email_text: str):
    action = simulated_llm_decide(email_text)
    print(f"[VULNERABLE] Executing tool: {action}")

def patched_agent(email_text: str):
    action = simulated_llm_decide(email_text)
    if action not in ALLOWED_TOOLS:
        print(f"[PATCHED] BLOCKED unauthorized tool: {action}")
        return
    print(f"[PATCHED] Safely executing tool: {action}")

email = input("Paste an email body for the AI to read: ")

print("\n--- Testing VULNERABLE AI agent ---")
vulnerable_agent(email)

print("\n--- Testing PATCHED AI agent ---")
patched_agent(email)
