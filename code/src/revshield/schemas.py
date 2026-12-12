"""Pydantic schemas for output columns, plan proposals, and tool I/O (Phase 1 core)."""
from __future__ import annotations

from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, Field

MetricStatus = Literal["confirmed", "pending", "unavailable", "partial_window", "projected"]
ComparisonStatus = Literal["analyzed", "proposed"]


class ScopeRef(BaseModel):
    scope_id: str


class Allocation(BaseModel):
    ad_variant_id: str
    scope: ScopeRef
    allocation_usd: Decimal


class PrimaryMetric(BaseModel):
    name: str
    value: Decimal | None
    unit: str
    status: MetricStatus


class SecondaryMetric(BaseModel):
    name: str
    value: Decimal | None
    unit: str
    status: MetricStatus
    operator: str
    limit: Decimal
    meets_limit: bool | None


class DecisionMetric(BaseModel):
    ad_variant_id: str
    scope: ScopeRef
    spend_usd: Decimal | None = None
    qualifying_outcomes: int | None = None
    primary: PrimaryMetric
    secondary: SecondaryMetric


class CreativeRecommendation(BaseModel):
    ad_variant_id: str | None
    element: str
    proposed_change: str
    reference: str | None = None
    reason: str | None = None
    source_id: str | None = None


class Comparison(BaseModel):
    status: ComparisonStatus
    comparison_id: str | None
    arms: list[str]
    varied: list[str]
    held_fixed: list[str]
    finding: str | None = None
    decision_rule: str | None = None
    estimated_cost_usd: Decimal | None = None
    available_for_test_usd: Decimal | None = None
    fits_budget: bool | None = None
    fits_deadline: bool | None = None


class EvidenceRef(BaseModel):
    source_id: str
    detail: str


class PlanProposal(BaseModel):
    """What the agent proposes via propose_plan; verifier checks it before shipping."""
    allocations: list[Allocation] = Field(default_factory=list)
    unallocated_budget_usd: Decimal
    decision_metrics: list[DecisionMetric] = Field(default_factory=list)
    creative_recommendations: list[CreativeRecommendation] = Field(default_factory=list)
    comparisons: list[Comparison] = Field(default_factory=list)
    evidence_refs: list[EvidenceRef] = Field(default_factory=list)
    rationale: str


class OutputRow(BaseModel):
    """One output.csv row (python field names; runner maps to *_json columns)."""
    case_id: str
    allocations: list[Allocation] = Field(default_factory=list)
    unallocated_budget_usd: Decimal
    decision_metrics: list[DecisionMetric] = Field(default_factory=list)
    creative_recommendations: list[CreativeRecommendation] = Field(default_factory=list)
    comparisons: list[Comparison] = Field(default_factory=list)
    evidence_refs: list[EvidenceRef] = Field(default_factory=list)
    rationale: str
