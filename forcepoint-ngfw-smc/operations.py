"""
Copyright start
MIT License
Copyright (c) 2026 Fortinet Inc
Copyright end
"""

from smc import session
from smc.elements.network import IPList, Host, DomainName
from smc.policy.layer3 import FirewallTemplatePolicy, FirewallPolicy
from smc.policy.rule import IPv6Rule, Rule
from connectors.core.connector import get_logger, ConnectorError

logger = get_logger('forcepoint-ngfw-smc')


class Forcepoint:
    def __init__(self, config):
        server_url = config.get('server_url')
        self.base_url = server_url.strip('/')
        if not self.base_url.startswith('https://') and not self.base_url.startswith('http://'):
            self.base_url = 'https://{0}'.format(self.base_url)
        else:
            self.base_url = self.base_url
        self.api_key = config.get('api_key')
        self.api_version = config.get('api_version')
        self.verify_ssl = config.get('verify_ssl')

    def login(self):
        return session.login(
            url=self.base_url,
            api_key=self.api_key,
            verify_ssl=self.verify_ssl,
            api_version=self.api_version
        )

    def logout(self):
        return session.logout()


def normalize_list(value):
    if value is None:
        return []
    if isinstance(value, str):
        return [ip.strip() for ip in value.split(",") if ip.strip()]
    if isinstance(value, list):
        return [str(ip).strip() for ip in value if str(ip).strip()]
    return []


def check_payload(payload):
    updated_payload = {}
    for key, value in payload.items():
        if isinstance(value, dict):
            nested = check_payload(value)
            if len(nested.keys()) > 0:
                updated_payload[key] = nested
        elif value is not None and value != '':
            updated_payload[key] = value
    return updated_payload


def check_connectivity(config, params=None):
    fp = None
    try:
        fp = Forcepoint(config)
        fp.login()
        return IPList.objects.limit(1)

    except Exception as err:
        logger.exception(str(err))
        raise ConnectorError(str(err))

    finally:
        if fp:
            fp.logout()


def create_iplist(config, params):
    fp = None
    try:
        fp = Forcepoint(config)
        fp.login()

        iplist_name = params.get("name")
        addresses = normalize_list(params.get("ip_list", []))
        comment = params.get("comment", "")

        ip_list = IPList.create(
            name=iplist_name,
            iplist=addresses,
            comment=comment
        )
        return {"name": ip_list.name, "addresses": ip_list.iplist, "comment": ip_list.comment}

    except Exception as err:
        logger.exception(str(err))
        raise ConnectorError(str(err))

    finally:
        if fp:
            fp.logout()


def get_all_iplist(config, params):
    fp = None
    try:
        ip_lists, response = [], []
        fp = Forcepoint(config)
        fp.login()

        iplist_name = params.get("name", "")
        limit = params.get("limit", 100)
        all_results = params.get("all_results", False)
        if iplist_name:
            ip_lists = list(IPList.objects.filter(name=iplist_name, exact_match=True))
        elif all_results:
            ip_lists = list(IPList.objects.all())
        else:
            ip_lists = list(IPList.objects.limit(limit))

        for ip_list in ip_lists:
            response.append({"name": ip_list.name, "addresses": ip_list.iplist, "comment": ip_list.comment})
        return response

    except Exception as err:
        logger.exception(str(err))
        raise ConnectorError(str(err))

    finally:
        if fp:
            fp.logout()


def update_iplist(config, params):
    fp = None
    try:
        fp = Forcepoint(config)
        fp.login()

        iplist_name = params.get("name")
        addresses = normalize_list(params.get("ip_list", []))
        is_override = params.get("is_override", False)

        if not list(IPList.objects.filter(name=iplist_name, exact_match=True)):
            raise ConnectorError(f"IP List {iplist_name} was not found.")

        ip_list = IPList.update_or_create(name=iplist_name, append_lists=not is_override, iplist=addresses)
        return {"name": ip_list.name, "addresses": ip_list.iplist, "comment": ip_list.comment}

    except Exception as err:
        logger.exception(str(err))
        raise ConnectorError(str(err))

    finally:
        if fp:
            fp.logout()


def delete_iplist(config, params):
    fp = None
    try:
        fp = Forcepoint(config)
        fp.login()

        iplist_name = params.get("name")

        try:
            IPList(iplist_name).delete()
        except Exception as err:
            raise ConnectorError(f"IP List {iplist_name} was not found.")

        return {"result": f"IP List {iplist_name} was deleted successfully."}

    except Exception as err:
        logger.exception(str(err))
        raise ConnectorError(str(err))

    finally:
        if fp:
            fp.logout()


def extract_host_address(host: Host):
    address = ""
    try:
        address = host.address
    except AttributeError:
        pass

    ipv6_address = ""
    try:
        ipv6_address = host.ipv6_address
    except AttributeError:
        pass

    return address, ipv6_address


def create_host(config, params):
    fp = None
    try:
        fp = Forcepoint(config)
        fp.login()

        host_name = params.get("host_name")
        ipv4_address = params.get("ipv4_address", "")
        ipv6_address = params.get("ipv6_address", "")
        secondary_addresses = normalize_list(params.get("secondary_addresses", []))
        comment = params.get("comment", "")

        if ipv4_address and ipv6_address:
            raise ConnectorError("Both address and ipv6_address were provided, choose just one.")

        host = Host.create(name=host_name, address=ipv4_address, ipv6_address=ipv6_address,
                           secondary=secondary_addresses,
                           comment=comment, third_party_monitoring=None, tools_profile_ref=None)
        address, ipv6_address = extract_host_address(host)
        return {
            "name": host.name,
            "address": address,
            "ipv6_address": ipv6_address,
            "secondary_address": host.secondary,
            "comment": host.comment
        }

    except Exception as err:
        logger.exception(str(err))
        raise ConnectorError(str(err))

    finally:
        if fp:
            fp.logout()


def get_all_hosts(config, params):
    fp = None
    try:
        host_lists, response = [], []
        fp = Forcepoint(config)
        fp.login()

        host_name = params.get("host_name", "")
        limit = params.get("limit", 100)
        all_results = params.get("all_results", False)

        if host_name:
            host_lists = list(Host.objects.filter(name=host_name, exact_match=True))
        elif all_results:
            host_lists = list(Host.objects.all())
        else:
            host_lists = list(Host.objects.limit(limit))

        for host in host_lists:
            address, ipv6_address = extract_host_address(host)
            response.append(
                {
                    "name": host.name,
                    "address": address,
                    "ipv6_address": ipv6_address,
                    "secondary_address": host.secondary,
                    "comment": host.comment
                }
            )
        return response

    except Exception as err:
        logger.exception(str(err))
        raise ConnectorError(str(err))

    finally:
        if fp:
            fp.logout()


def update_host(config, params):
    fp = None
    try:
        fp = Forcepoint(config)
        fp.login()

        host_name = params.get("host_name")
        secondary_addresses = normalize_list(params.get("secondary_addresses", []))
        payload = {
            "name": host_name,
            "address": params.get("address", ""),
            "ipv6_address": params.get("ipv6_address", ""),
            "secondary": secondary_addresses,
            "comment": params.get("comment", "")
        }
        kwargs = check_payload(payload)
        if not list(Host.objects.filter(name=host_name, exact_match=True)):
            raise ConnectorError(f"Host {host_name} was not found.")

        host = Host.update_or_create(**kwargs)
        address, ipv6_address = extract_host_address(host)
        return {
            "name": host.name,
            "address": address,
            "ipv6_address": ipv6_address,
            "secondary_address": host.secondary,
            "comment": host.comment
        }

    except Exception as err:
        logger.exception(str(err))
        raise ConnectorError(str(err))

    finally:
        if fp:
            fp.logout()


def delete_host(config, params):
    fp = None
    try:
        fp = Forcepoint(config)
        fp.login()

        host_name = params.get("host_name")
        try:
            Host(host_name).delete()
        except Exception as err:
            raise ConnectorError(f"Host {host_name} was not found.")

        return {"result": f"Host {host_name} was deleted successfully."}

    except Exception as err:
        logger.exception(str(err))
        raise ConnectorError(str(err))

    finally:
        if fp:
            fp.logout()


def create_domain(config, params):
    fp = None
    try:
        domain_name_entry = []
        fp = Forcepoint(config)
        fp.login()

        domain_name = params.get("domain_name")
        comment = params.get("comment", "")

        domain = DomainName.create(name=domain_name, domain_name_entry=domain_name_entry, comment=comment)
        return {"name": domain.name, "comment": domain.comment}

    except Exception as err:
        logger.exception(str(err))
        raise ConnectorError(str(err))

    finally:
        if fp:
            fp.logout()


def get_all_domains(config, params):
    fp = None
    try:
        domains, response = [], []
        fp = Forcepoint(config)
        fp.login()

        domain_name = params.get("domain_name", "")
        limit = params.get("limit", 100)
        all_results = params.get("all_results", False)

        if domain_name:
            domains = list(DomainName.objects.filter(name=domain_name, exact_match=True))
        elif all_results:
            domains = list(DomainName.objects.all())
        else:
            domains = list(DomainName.objects.limit(limit))

        for domain in domains:
            response.append({"name": domain.name, "comment": domain.comment})
        return response

    except Exception as err:
        logger.exception(str(err))
        raise ConnectorError(str(err))

    finally:
        if fp:
            fp.logout()


def delete_domain(config, params):
    fp = None
    try:
        fp = Forcepoint(config)
        fp.login()

        domain_name = params.get("domain_name")
        try:
            DomainName(domain_name).delete()
        except Exception as err:
            raise ConnectorError(f"Domain {domain_name} was not found.")

        return {"result": f"Domain {domain_name} was deleted successfully."}

    except Exception as err:
        logger.exception(str(err))
        raise ConnectorError(str(err))

    finally:
        if fp:
            fp.logout()


def create_firewall_policy(config, params):
    fp = None
    try:
        fp = Forcepoint(config)
        fp.login()

        name = params.get("name")
        template = params.get("template", "")

        firewall_policy = FirewallPolicy.create(name=name, template=template)

        return {"name": firewall_policy.name, "comment": firewall_policy.comment}

    except Exception as err:
        logger.exception(str(err))
        raise ConnectorError(str(err))

    finally:
        if fp:
            fp.logout()


def get_all_policy_template(config, params):
    fp = None
    try:
        fp = Forcepoint(config)
        fp.login()

        limit = params.get("limit", 100)
        all_results = params.get("all_results", False)

        policy_templates = []
        if all_results:
            policy_templates = list(FirewallTemplatePolicy.objects.all())
        else:
            policy_templates = list(FirewallTemplatePolicy.objects.limit(limit))

        outputs = []
        for policy_template in policy_templates:
            outputs.append({"Name": policy_template.name, "Comment": policy_template.comment})
        return outputs

    except Exception as err:
        logger.exception(str(err))
        raise ConnectorError(str(err))

    finally:
        if fp:
            fp.logout()


def get_all_firewall_policy(config, params):
    fp = None
    try:
        firewall_policies, response = [], []
        fp = Forcepoint(config)
        fp.login()

        limit = params.get("limit", 100)
        all_results = params.get("all_results", False)

        if all_results:
            firewall_policies = list(FirewallPolicy.objects.all())
        else:
            firewall_policies = list(FirewallPolicy.objects.limit(limit))

        for firewall_policy in firewall_policies:
            response.append({"name": firewall_policy.name, "comment": firewall_policy.comment})
        return response

    except Exception as err:
        logger.exception(str(err))
        raise ConnectorError(str(err))

    finally:
        if fp:
            fp.logout()


def delete_firewall_policy(config, params):
    fp = None
    try:
        fp = Forcepoint(config)
        fp.login()

        policy_name = params.get("policy_name")
        try:
            FirewallPolicy(policy_name).delete()
        except Exception as err:
            raise ConnectorError(f"Firewall policy {policy_name} was not found.")

        return {"result": f"Domain {policy_name} was deleted successfully."}

    except Exception as err:
        logger.exception(str(err))
        raise ConnectorError(str(err))

    finally:
        if fp:
            fp.logout()


def handle_rule_entities(ip_lists, host_list, domain_list):
    entities = []

    for ip_list in ip_lists:
        entities.extend(list(IPList.objects.filter(name=ip_list, exact_match=True)))

    for host in host_list:
        entities.extend(list(Host.objects.filter(name=host, exact_match=True)))

    for domain in domain_list:
        entities.extend(list(DomainName.objects.filter(name=domain, exact_match=True)))

    return entities


def create_rule(config, params):
    fp = None
    try:
        fp = Forcepoint(config)
        fp.login()

        policy_name = params.get("policy_name")
        rule_name = params.get("rule_name")
        ip_version = params.get("ip_version", "V4")
        source_ip_list = normalize_list(params.get("source_ip_list", []))
        source_host = normalize_list(params.get("source_host", []))
        source_domain = normalize_list(params.get("source_domain", []))
        dest_ip_list = normalize_list(params.get("destination_ip_list", []))
        dest_host = normalize_list(params.get("destination_host", []))
        dest_domain = normalize_list(params.get("destination_domain", []))
        action = params.get("action", "")
        comment = params.get("comment", "")

        if not any([source_ip_list, source_host, source_domain, dest_ip_list, dest_host, dest_domain]):
            raise ConnectorError("No sources or destinations were provided, provide at least one.")

        if not list(FirewallPolicy.objects.filter(name=policy_name, exact_match=True)):
            raise ConnectorError(f"Firewall policy {policy_name} was not found.")
        firewall_policy = FirewallPolicy(policy_name)
        sources = handle_rule_entities(source_ip_list, source_host, source_domain)
        destinations = handle_rule_entities(dest_ip_list, dest_host, dest_domain)

        if ip_version == "V4":
            rule = firewall_policy.fw_ipv4_access_rules.create(
                name=rule_name, sources=sources, destinations=destinations, action=action, comment=comment
            )
        else:
            rule = firewall_policy.fw_ipv6_access_rules.create(
                name=rule_name, sources=sources, destinations=destinations, action=action, comment=comment
            )

        return {
            "name": rule.name,
            "id": rule.tag,
            "action": rule.action.action,
            "sources": [source.name for source in rule.sources.all()],
            "destinations": [dest.name for dest in rule.destinations.all()],
            "services": [service.name for service in rule.services.all()],
            "ip_version": ip_version,
            "comment": rule.comment,
        }

    except Exception as err:
        logger.exception(str(err))
        raise ConnectorError(str(err))

    finally:
        if fp:
            fp.logout()


def get_policy_rules(policy, ip_version: str = "", all_rules: bool = True):
    ipv4_rules = list(policy.fw_ipv4_access_rules.all())
    ipv6_rules = list(policy.fw_ipv6_access_rules.all())

    if all_rules:
        return ipv4_rules + ipv6_rules
    else:
        if ip_version == "V4":
            return ipv4_rules
        else:
            return ipv6_rules


def get_rule_ip_version(rule):
    if isinstance(rule, IPv6Rule):
        return "V6"
    else:
        return "V4"


def get_all_rules(config, params):
    fp = None
    try:
        fp = Forcepoint(config)
        fp.login()

        policy_name = params.get("policy_name", "")

        if not list(FirewallPolicy.objects.filter(name=policy_name, exact_match=True)):
            raise ConnectorError(f"Firewall policy {policy_name} was not found.")
        policy = FirewallPolicy(policy_name)

        rules = []
        policy_rules = get_policy_rules(policy)
        for rule in policy_rules:
            rules.append(
                {
                    "name": rule.name,
                    "id": rule.tag,
                    "ip_version": get_rule_ip_version(rule),
                    "sources": [source.name for source in rule.sources.all()],
                    "destinations": [dest.name for dest in rule.destinations.all()],
                    "services": [service.name for service in rule.services.all()],
                    "actions": rule.action.action,
                    "comment": rule.comment,
                }
            )
        return rules

    except Exception as err:
        logger.exception(str(err))
        raise ConnectorError(str(err))

    finally:
        if fp:
            fp.logout()


def get_rule_from_policy(policy, rule_name: str, ip_version: str = "", all_rules: bool = True):
    rules = get_policy_rules(policy, ip_version, all_rules)
    for rule in rules:
        if rule.name == rule_name:
            return rule
    raise ConnectorError(f"Rule with name {rule_name} was not found in policy {policy.name}.")


def update_rule(config, params):
    fp = None
    try:
        fp = Forcepoint(config)
        fp.login()

        policy_name = params.get("policy_name")
        rule_name = params.get("rule_name")
        ip_version = params.get("ip_version", "")
        is_override = params.get("is_override", False)
        source_ip_list = normalize_list(params.get("source_ip_list", []))
        source_host = normalize_list(params.get("source_host", []))
        source_domain = normalize_list(params.get("source_domain", []))
        dest_ip_list = normalize_list(params.get("destination_ip_list", []))
        dest_host = normalize_list(params.get("destination_host", []))
        dest_domain = normalize_list(params.get("destination_domain", []))
        action = params.get("action", "")
        comment = params.get("comment", "")

        if not list(FirewallPolicy.objects.filter(name=policy_name, exact_match=True)):
            raise ConnectorError(f"Firewall policy {policy_name} was not found.")
        policy = FirewallPolicy(policy_name)
        rule = get_rule_from_policy(policy, rule_name, ip_version, all_rules=False)
        sources = handle_rule_entities(source_ip_list, source_host, source_domain)
        destinations = handle_rule_entities(dest_ip_list, dest_host, dest_domain)

        prev_dest = list(rule.destinations.all())
        prev_source = list(rule.sources.all())
        if action:
            rule.action.update(action=[action])

        if comment:
            rule.update(comment=comment)

        if sources:
            if not is_override:
                sources = sources + prev_source
            rule.sources.add_many(sources)
            rule.save()

        if destinations:
            if not is_override:
                destinations = destinations + prev_dest
            rule.destinations.add_many(destinations)
            rule.save()

        return {"result": f"The rule {rule.name} to the policy {policy_name} was updated successfully."}

    except Exception as err:
        logger.exception(str(err))
        raise ConnectorError(str(err))

    finally:
        if fp:
            fp.logout()


def delete_rule(config, params):
    fp = None
    try:
        fp = Forcepoint(config)
        fp.login()

        policy_name = params.get("policy_name", "")
        rule_name = params.get("rule_name", "")
        ip_version = params.get("ip_version", "")

        if not list(FirewallPolicy.objects.filter(name=policy_name, exact_match=True)):
            raise ConnectorError(f"Firewall policy {policy_name} was not found.")

        policy = FirewallPolicy(policy_name)
        rule = get_rule_from_policy(policy, rule_name, ip_version)
        rule.delete()
        return {"result": f"Rule {rule_name} was deleted successfully."}

    except Exception as err:
        logger.exception(str(err))
        raise ConnectorError(str(err))

    finally:
        if fp:
            fp.logout()


def _check_health(config):
    try:
        check_connectivity(config)
        return True
    except Exception as err:
        logger.exception("{0}".format(str(err)))
        raise ConnectorError("{0}".format(str(err)))


operations = {
    'create_iplist': create_iplist,
    'get_all_iplist': get_all_iplist,
    'update_iplist': update_iplist,
    'delete_iplist': delete_iplist,
    'create_host': create_host,
    'get_all_hosts': get_all_hosts,
    'update_host': update_host,
    'delete_host': delete_host,
    'create_domain': create_domain,
    'get_all_domains': get_all_domains,
    'delete_domain': delete_domain,
    'create_firewall_policy': create_firewall_policy,
    'get_all_policy_template': get_all_policy_template,
    'get_all_firewall_policy': get_all_firewall_policy,
    'delete_firewall_policy': delete_firewall_policy,
    'create_rule': create_rule,
    'get_all_rules': get_all_rules,
    'update_rule': update_rule,
    'delete_rule': delete_rule
}
