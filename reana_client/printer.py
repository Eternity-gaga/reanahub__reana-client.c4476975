# -*- coding: utf-8 -*-
#
# This file is part of REANA.
# Copyright (C) 2021 CERN.
#
# REANA is free software; you can redistribute it and/or modify it
# under the terms of the MIT License; see LICENSE file for more details.

"""reana-client output print configuration."""

import click

from reana_client.config import (
    PRINTER_COLOUR_ERROR,
    PRINTER_COLOUR_INFO,
    PRINTER_COLOUR_SUCCESS,
    PRINTER_COLOUR_WARNING,
)


def display_message(msg, msg_type=None, indented=False):
    """Display messages in console.

    :param msg: Message to display
    :param msg_type: Type of message (info/note/warning/error)
    :param indented: Message indented or not
    :type msg: str
    :type msg_type: str
    :type indented: bool
    """
    color_map = {
        'info': PRINTER_COLOUR_INFO,
        'note': PRINTER_COLOUR_INFO,  # Assuming note uses same color as info
        'warning': PRINTER_COLOUR_WARNING,
        'error': PRINTER_COLOUR_ERROR,
        'success': PRINTER_COLOUR_SUCCESS
    }
    
    color = color_map.get(msg_type)
    formatted_msg = msg
    
    if indented:
        formatted_msg = '    ' + formatted_msg
        
    if color:
        click.secho(formatted_msg, fg=color)
    else:
        click.echo(formatted_msg)
