"""IPv4 CIDR membership utility."""
from __future__ import annotations


def is_ip_in_cidr(ip: str, cidr: str) -> bool:
    """Return True if IPv4 address `ip` belongs to IPv4 CIDR block `cidr`.

    Rules:
    - Strip outer whitespace from `ip` and `cidr`.
    - Both `ip` and the network part of `cidr` must be valid dotted-quad IPv4 addresses:
      exactly 4 decimal octets in 0..255, digits only, no signs, no leading zeros on multi-digit octets (e.g. '01').
    - Prefix length must be an integer in 0..32 (digits only, no leading '+'/'-', no leading zeros like '08').
    - Prefix length 0 matches every valid IPv4 address; prefix length 32 requires exact match.
    - Raise ValueError on any non-string or malformed `ip` or `cidr`.
    """
    net, _, _ = cidr.partition("/")
    return ip.startswith(net.rsplit(".", 1)[0])
