from __future__ import annotations

from enum import StrEnum, EnumType
from typing import Any, Optional


class _EnhancedStrEnumMeta(EnumType):
    """Metaclass to enable 'in' operator for enhanced enum"""

    def __contains__(cls, item: Any) -> bool:
        """Enable case-insensitive 'in' checks"""
        if isinstance(item, cls):
            return True
        elif isinstance(item, str):
            return any(member.value.lower() == item.lower() for member in cls)
        return False


class _EnhancedStrEnum(StrEnum, metaclass=_EnhancedStrEnumMeta):
    def __new__(cls, value: Any) -> _EnhancedStrEnum:
        """Make enum inzialization from string case-insensitive"""
        case_insensitive_member = cls._missing_(value=value)
        if case_insensitive_member is not None:
            return case_insensitive_member

        # Normal enum behavior
        obj = str.__new__(cls, value)
        obj._value_ = value
        return obj

    @classmethod
    def _missing_(cls, value: Any) -> Optional[_EnhancedStrEnum]:
        """Case-insensitive lookup for missing values"""
        if isinstance(value, str):
            for member in cls:
                if member.value.lower() == value.lower():
                    return member
        return None

    @classmethod
    def values(cls) -> list[str]:
        """Return all enum values as strings"""
        return [member.value for member in cls]

    def __str__(self) -> str:
        """Return the string value when print() is called"""
        return str(self.value)

    def __repr__(self) -> str:
        """Return the string value as proper representation"""
        return f"{self.value!r}"

    def __eq__(self, other: Any) -> bool:
        """Case-insensitive equality comparison"""
        if isinstance(other, self.__class__):
            return self.value.lower() == other.value.lower()
        elif isinstance(other, str):
            return self.value.lower() == other.lower()
        return False

    def __hash__(self) -> int:
        """Ensure hash is consistent with case-insensitive equality"""
        return hash(self.value.lower())
