"""Bits and bytes related humanization."""

from __future__ import annotations

__lazy_modules__ = {"humanize.i18n"}

from humanize.i18n import _gettext as _
from humanize.i18n import _gettext_noop as N_

suffixes = {
    "decimal": (
        N_("kB"),
        N_("MB"),
        N_("GB"),
        N_("TB"),
        N_("PB"),
        N_("EB"),
        N_("ZB"),
        N_("YB"),
        N_("RB"),
        N_("QB"),
    ),
    "binary": (
        N_("KiB"),
        N_("MiB"),
        N_("GiB"),
        N_("TiB"),
        N_("PiB"),
        N_("EiB"),
        N_("ZiB"),
        N_("YiB"),
        N_("RiB"),
        N_("QiB"),
    ),
    "gnu": "KMGTPEZYRQ",
}


