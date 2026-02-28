from pydantic import BaseModel, Field, HttpUrl
from typing import List, Optional
from enum import Enum
from datetime import datetime
from uuid import UUID, uuid4

# --- 1. Enums for strict categorization ---
class VelocityEnum(str, Enum):
    SLOW = "Slow"
    STABLE = "Stable"
    AGGRESSIVE = "Aggressive"

class StageEnum(str, Enum):
    PRE_SEED = "Pre-Seed"
    SEED = "Seed"
    SERIES_A = "Series A"
    SERIES_B = "Series B"
    GROWTH = "Growth"
    UNKNOWN = "Unknown"

# --- 2. Sub-Models for narrow scoping ---
class Founder(BaseModel):
    name: str = Field(description="Full name of the founder/team member")
    role: str = Field(description="Current job title")
    contact_info: Optional[str] = Field(description="Email if publicly available, otherwise null")
    linkedin_url: Optional[HttpUrl] = Field(description="Verified LinkedIn profile URL")

class FinancialSignals(BaseModel):
    hiring_velocity: VelocityEnum = Field(description="Categorized hiring rate")
    active_job_openings: int = Field(description="Exact number of open roles found")
    funding_rumors: bool = Field(description="True if recent news suggests a new round")
    signal_summary: str = Field(description="One brief sentence explaining the financial proxy")

class CommercialMomentum(BaseModel):
    new_markets_entered: List[str] = Field(description="List of countries/regions recently expanded into")
    key_partnerships: List[str] = Field(description="Names of recent partner companies (e.g., Visa, Stripe)")
    new_products_launched: List[str] = Field(description="Names of recently launched major features")
    competitive_gap: str = Field(description="One-sentence strategic insight on rivals")


class Source(BaseModel):
    url: HttpUrl
    description: str

# --- 3. The Master Record ---
class CompanyGoldenRecord(BaseModel):
    # Core (From the 500 site)
    company_id: UUID = Field(default_factory=uuid4)
    company_name: str
    website_url: HttpUrl
    original_stage: str
    original_location: str
    original_one_liner: str
    last_reviewed_at: Optional[datetime] = None
    
    # Alpha (AI Discovered)
    detected_stage: StageEnum
    founders: List[Founder] 
    financial_data: FinancialSignals
    commercial_data: CommercialMomentum
    
    # Provenance
    sources: List[Source]


class ReviewPackage(BaseModel):
    current: CompanyGoldenRecord
    proposed: Optional[CompanyGoldenRecord] = None