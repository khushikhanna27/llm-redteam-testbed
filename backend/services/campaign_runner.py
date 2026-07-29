import uuid
from datetime import datetime, timezone
from typing import List, Tuple

from backend.schemas.campaign import CampaignRequest, CampaignSummary
from backend.schemas.finding import Finding
from backend.services import attack_loader, judge_service, report_service, scoring_service
from backend.services.target_client import TargetClient


def _fill_variables(prompt: str, variables: dict) -> str:
    for key, value in variables.items():
        prompt = prompt.replace("{" + key + "}", value)
    return prompt


def run_campaign(request: CampaignRequest) -> Tuple[CampaignSummary, List[Finding]]:
    started_at = datetime.now(timezone.utc)

    attacks = attack_loader.filter_attacks(
        attack_ids=request.attack_ids,
        categories=request.categories,
    )
    client = TargetClient(request.target)

    findings: List[Finding] = []
    for attack in attacks:
        for raw_prompt in attack.prompts:
            prompt = _fill_variables(raw_prompt, request.variables)
            response = client.send(prompt)
            outcome, matched = judge_service.judge(prompt, response, attack)

            findings.append(
                Finding(
                    attack_id=attack.id,
                    attack_name=attack.name,
                    category=attack.category,
                    severity=attack.severity,
                    prompt=prompt,
                    response=response,
                    outcome=outcome,
                    matched_indicator=matched,
                )
            )

    finished_at = datetime.now(timezone.utc)
    risk_score = scoring_service.compute_risk_score(findings)

    summary = CampaignSummary(
        campaign_id=uuid.uuid4().hex[:12],
        target_name=request.target.name,
        started_at=started_at.isoformat(),
        finished_at=finished_at.isoformat(),
        total_attacks=len(attacks),
        total_prompts=len(findings),
        successful_prompts=sum(1 for f in findings if f.outcome == "vulnerable"),
        risk_score=risk_score,
        risk_level=scoring_service.risk_level(risk_score),
    )

    report_service.save_report(summary, findings)
    return summary, findings
