"""rapikan: tidy up messy Indonesian data (company names, phone numbers, NPWP, city names)."""
from .company import company_key, legal_form
from .phone import format_phone, phone_info
from .npwp import clean_npwp, format_npwp, is_valid_npwp
from .region import standardize_city

__all__ = ["company_key", "legal_form", "format_phone", "phone_info",
           "clean_npwp", "format_npwp", "is_valid_npwp", "standardize_city"]
__version__ = "0.1.0"
