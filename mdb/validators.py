import re

from django.core.validators import RegexValidator

# http://en.wikipedia.org/wiki/Hostname#Restrictions_on_valid_host_names
hostname_re = re.compile(r"^(?!-)[-a-z0-9]+(?<!-)$", re.IGNORECASE)
validate_hostname = RegexValidator(
    regex=hostname_re, message="Enter a valid hostname", code="invalid"
)

macaddr_re = re.compile(r"^([0-9A-F]{2}[:]){5}([0-9A-F]{2})$", re.IGNORECASE)
validate_macaddr = RegexValidator(
    regex=macaddr_re, message="Enter a valid MAC address", code="invalid"
)

# A record's name or target is one field of its line in the zone file: whitespace would
# start the next field. A TTL has its own field on the record.
validate_record_name = RegexValidator(
    regex=re.compile(r"^\S+$"),
    message="Enter a name without spaces. A record's TTL goes in its TTL field.",
    code="invalid",
)
