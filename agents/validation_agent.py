from pydantic import BaseModel, Field, ValidationError

class FinancialInput(BaseModel):
    annual_income: float = Field(..., gt=0)
    cash_deposits: float = Field(..., ge=0)
    foreign_assets: bool
    high_value_transactions: float = Field(..., ge=0)
    tds_deducted: float = Field(..., ge=0)
    itr_filed: bool


def validate(data):
    try:
        return FinancialInput(**data)
    except ValidationError as e:
        return str(e)