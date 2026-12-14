"""Adamson Conditional Operator Methodology, distribution edition."""
from .governance import Proposal, resolve
from .operators import (IF, WHEN, BECAUSE, ONLY_IF, UNLESS, EXCEPT, BUT,
                        HOWEVER, WHEREAS, ALTHOUGH, THEN, SO, SO_THAT,
                        OTHERWISE, IF_NOT, EVEN_IF, THEREFORE, UNTIL)
__version__ = "1.0.0"
__all__ = ["Proposal", "resolve", "IF", "WHEN", "BECAUSE", "ONLY_IF",
           "UNLESS", "EXCEPT", "BUT", "HOWEVER", "WHEREAS", "ALTHOUGH",
           "THEN", "SO", "SO_THAT", "OTHERWISE", "IF_NOT", "EVEN_IF",
           "THEREFORE", "UNTIL"]
