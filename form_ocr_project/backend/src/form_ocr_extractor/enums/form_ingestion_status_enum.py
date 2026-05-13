from common.enums import _EnhancedStrEnum


class FormIngestionStatusEnum(_EnhancedStrEnum):
    UPLOADED = "uploaded"
    FIELDS_SET = "fields_set"
    ANCHOR_ADDED = "anchor_added"
    DONE = "done"
