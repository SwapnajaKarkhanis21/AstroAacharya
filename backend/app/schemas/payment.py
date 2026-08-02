from pydantic import BaseModel


class PaymentUploadResponse(BaseModel):
    success: bool
    message: str
    payment_status: str
    report_code: str
