# -*- coding: utf-8 -*-
#
# This file is part of REANA.
# Copyright (C) 2020 CERN.
#
# REANA is free software; you can redistribute it and/or modify it
# under the terms of the MIT License; see LICENSE file for more details.
"""REANA client CLI API docs generation."""

from inspect import cleandoc

import click

from reana_client.cli import cli

CLI_API_URL = "https://reana-client.readthedocs.io/en/latest/#cli-api"


def _print_code_block(content, lang=""):
    print("```{}".format(lang))
    print(content)
    print("```")


def generate_cli_docs():
    """Generate Markdown friendly CLI API documentation."""
    # Print header
    print("# REANA Client CLI API Documentation")
    print(f"\nFor the most up-to-date documentation, please visit [the official docs]({CLI_API_URL}).\n")
    
    # Get the root command group
    ctx = click.Context(cli, info_name="reana-client")
    
    # Print each command and its subcommands recursively
    def _print_command(command, parent=None):
        # Build command path
        cmd_path = parent + " " + command.name if parent else command.name
        
        # Print command header
        print(f"## `{cmd_path}`")
        print()
        
        # Print command help
        if command.help:
            print(cleandoc(command.help))
            print()
        
        # Print usage
        print("### Usage")
        print()
        _print_code_block(ctx.command.get_help(ctx), "bash")
        print()
        
        # Print options if any
        if command.params:
            print("### Options")
            print()
            for param in command.params:
                if isinstance(param, click.Option):
                    # Format option names
                    opts = ", ".join(sorted(param.opts, reverse=True))
                    if param.metavar:
                        opts += f" {param.metavar}"
                    # Print option
                    print(f"- `{opts}`")
                    if param.help:
                        print(f"  {param.help}")
                    print()
        
        # Recurse into subcommands if any
        if isinstance(command, click.Group):
            for subcmd_name in command.list_commands(ctx):
                subcmd = command.get_command(ctx, subcmd_name)
                if subcmd:
                    _print_command(subcmd, cmd_path)
    
    # Start printing from root command
    _print_command(cli)


if __name__ == "__main__":
    generate_cli_docs()
