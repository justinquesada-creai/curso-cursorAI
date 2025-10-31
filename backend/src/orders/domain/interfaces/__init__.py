"""
Domain Interfaces for Orders

Interfaces (contratos) que el dominio define para sus dependencias.
"""
from .repositories import IOrderRepository

__all__ = ["IOrderRepository"]

