"""Validated engagement inputs; targets and assumptions are not observed outcomes."""
from pydantic import BaseModel, Field, ConfigDict, field_validator

CAPABILITIES = ['Strategy', 'Operating model', 'Metadata', 'Data quality', 'MDM', 'Adoption', 'AI readiness']

class Discovery(BaseModel):
    model_config = ConfigDict(extra='forbid')
    client: str = Field(default='Atlas Harbor Financial (fictional)', min_length=1, max_length=150)
    objectives: list[str] = Field(default_factory=lambda: ['Trusted customer reporting', 'Snowflake migration readiness', 'Faster data discovery'])
    scope: str = Field(default='Customer domain pilot across CRM and core banking; exclude production writes and regulatory certification.', max_length=3000)
    sponsor: str = Field(default='Chief Data Officer (fictional role)', min_length=1, max_length=150)
    budget: float = Field(default=120000, gt=0, le=10000000)
    available_fte: float = Field(default=2, gt=0, le=100)
    priority: str = Field(default='Customer trust and migration readiness', max_length=300)
    constraints: str = Field(default='Small stewardship team; 90-day pilot; no new paid platform commitments.', max_length=2000)
    stakeholders: list[str] = Field(default_factory=lambda: ['CDO sponsor', 'Customer domain owner', 'Data steward', 'Platform engineer', 'Privacy lead', 'Finance partner'])

class Assessment(BaseModel):
    model_config = ConfigDict(extra='forbid')
    scores: dict[str, int] = Field(default_factory=lambda: dict(zip(CAPABILITIES, [2, 1, 2, 2, 1, 1, 1])))
    targets: dict[str, int] = Field(default_factory=lambda: {c: 3 for c in CAPABILITIES})
    readiness: int = Field(default=2, ge=1, le=5)
    target_metadata: float = Field(default=90, ge=0, le=100)
    target_quality: float = Field(default=95, ge=0, le=100)
    target_stewardship: float = Field(default=100, ge=0, le=100)
    target_adoption: float = Field(default=60, ge=0, le=100)
    @field_validator('scores', 'targets')
    @classmethod
    def valid_scores(cls, value):
        if set(value) != set(CAPABILITIES) or any(isinstance(v,bool) or not 1 <= v <= 5 for v in value.values()):
            raise ValueError('Provide all seven capability scores on the 1–5 scale')
        return value

class ValueAssumptions(BaseModel):
    model_config = ConfigDict(extra='forbid')
    analysts: int = Field(default=20, ge=0, le=10000)
    searches_per_week: int = Field(default=5, ge=0, le=1000)
    current_minutes: float = Field(default=30, ge=0, le=1000)
    target_minutes: float = Field(default=15, ge=0, le=1000)
    hourly_cost: float = Field(default=75, ge=0, le=10000)
    adoption_fraction: float = Field(default=.6, ge=0, le=1)
    realization_fraction: float = Field(default=.5, ge=0, le=1)
    implementation_cost: float = Field(default=90000, ge=0, le=10000000)
    annual_operating_cost: float = Field(default=12000, ge=0, le=10000000)

class MetadataDraft(BaseModel):
    model_config = ConfigDict(extra='forbid')
    description: str = Field(min_length=1, max_length=1500)
    glossary_term: str = Field(min_length=1, max_length=150)
    owner: str = Field(default='Customer domain owner', min_length=1, max_length=150)
    steward: str = Field(default='Customer data steward', min_length=1, max_length=150)
    classification: str = Field(default='Internal', pattern='^(Internal|Confidential|Restricted)$')
    critical: bool = False
    rationale: str = Field(min_length=1, max_length=1500)
