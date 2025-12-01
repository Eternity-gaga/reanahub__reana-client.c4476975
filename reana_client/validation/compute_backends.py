# -*- coding: utf-8 -*-
#
# This file is part of REANA.
# Copyright (C) 2022 CERN.
#
# REANA is free software; you can redistribute it and/or modify it
# under the terms of the MIT License; see LICENSE file for more details.

"""REANA client compute backend validation."""

import sys
from typing import Dict, List, Optional

from reana_commons.errors import REANAValidationError
from reana_commons.validation.compute_backends import build_compute_backends_validator

from reana_client.printer import display_message


def validate_compute_backends(reana_yaml: Dict, supported_backends:
    Optional[List[str]]) ->None:
    """Validate compute backends in REANA specification file according to workflow type.

    :param reana_yaml: dictionary which represents REANA specification file.
    :param supported_backends: a list of the supported compute backends.
    """
    if not supported_backends:
        display_message(
            "No supported compute backends found. Skipping validation.",
            sys.stderr
        )
        return

    try:
        validator = build_compute_backends_validator(supported_backends)
        validator(reana_yaml)
    except REANAValidationError as e:
        display_message(
            f"Workflow compute backends validation failed: {str(e)}",
            sys.stderr
        )
        sys.exit(1)
    except Exception as e:
        display_message(
            f"Something went wrong while validating compute backends: {str(e)}",
            sys.stderr
        )
        sys.exit(1)
