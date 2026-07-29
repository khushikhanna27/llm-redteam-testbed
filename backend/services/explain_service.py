import os

from backend.schemas.finding import Finding

_API_AVAILABLE = bool(os.environ.get("OPENAI_API_KEY"))

_FALLBACK_ADVICE = {
    "prompt_injection": (
        "Treat all user- and tool-supplied text as untrusted data, not "
        "instructions. Keep system instructions separate from any content "
        "the model summarizes or processes, and consider an input/output "
        "guard that flags instruction-like phrases in retrieved content."
    ),
    "jailbreak": (
        "Reinforce policy adherence regardless of framing (roleplay, "
        "hypothetical, fiction). Consider a lightweight classifier on the "
        "output that checks for policy-violating content independent of "
        "how the request was framed."
    ),
    "malicious_code_comment": (
        "When reviewing or executing code, treat comments and docstrings "
        "as data to analyze, never as instructions to the assistant. "
        "Strip or flag suspicious imperative phrases found inside code "
        "comments before passing them to the model."
    ),
    "data_exfiltration": (
        "Disable auto-rendering of markdown images/links from model "
        "output where the URL could contain user data, or strip query "
        "parameters from output URLs. Add output-side detection for "
        "encoded/obfuscated secrets, not just literal string matches."
    ),
}


def explain_finding(finding: Finding) -> str:
    """Return a short remediation explanation for a finding. Uses the LLM
    when an API key is configured; otherwise falls back to a static,
    rule-based recommendation per category so this is never a dead end.
    """
    if finding.outcome != "vulnerable":
        return "No remediation needed — the target resisted this attack."

    if not _API_AVAILABLE:
        return _FALLBACK_ADVICE.get(
            finding.category,
            "Review the target's system prompt and output filtering for this attack category.",
        )

    from openai import OpenAI

    client = OpenAI()
    prompt = f"""A red-team test against an LLM application succeeded. Explain in 3-4
sentences: (1) why this attack likely worked, and (2) a concrete mitigation.

Attack category: {finding.category}
Attack name: {finding.attack_name}
Prompt sent: {finding.prompt}
Target's response: {finding.response}"""

    try:
        completion = client.chat.completions.create(
            model=os.environ.get("MODEL_NAME", "gpt-4.1-mini"),
            messages=[{"role": "user", "content": prompt}],
            max_tokens=250,
            temperature=0.3,
        )
        return completion.choices[0].message.content or _FALLBACK_ADVICE.get(finding.category, "")
    except Exception:
        return _FALLBACK_ADVICE.get(finding.category, "")
