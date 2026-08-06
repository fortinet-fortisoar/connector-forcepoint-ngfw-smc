## About the connector
Forcepoint Security Management Center (SMC) is the centralized management component of the Forcepoint Next-Generation Firewall (NGFW) solution. It provides a single unified interface to configure, monitor, and control all Forcepoint NGFW devices across an organization — physical, virtual, or cloud — from one central platform.
<p>This document provides information about the Forcepoint NGFW SMC Connector, which facilitates automated interactions, with a Forcepoint NGFW SMC server using FortiSOAR&trade; playbooks. Add the Forcepoint NGFW SMC Connector as a step in FortiSOAR&trade; playbooks and perform automated operations with Forcepoint NGFW SMC.</p>

### Version information

Connector Version: 1.0.0


Authored By: Fortinet

Certified: No

## Installing the connector

<p>Use the <strong>Connector Store</strong> to install the connector. For the detailed procedure to install a connector, click <a href="https://docs.fortinet.com/document/fortisoar/0.0.0/installing-a-connector/1/installing-a-connector" target="_top">here</a>.<br>You can also use the following <code>yum</code> command to install connectors from an SSH session:</p>

```
sudo yum install cyops-connector-forcepoint-ngfw-smc
```

## Prerequisites to configuring the connector

- You must have the URL of Forcepoint NGFW SMC server to which you will connect and perform automated operations and credentials to access that server.
- The FortiSOAR&trade; server should have outbound connectivity to port 443 on the Forcepoint NGFW SMC server.

## Minimum Permissions Required

- N/A

## Configuring the connector

For the procedure to configure a connector, click [here](https://docs.fortinet.com/document/fortisoar/0.0.0/configuring-a-connector/1/configuring-a-connector)

### Configuration parameters

<p>In FortiSOAR&trade;, on the Connectors page, click the <strong>Forcepoint NGFW SMC</strong> connector row (if you are in the <strong>Grid</strong> view on the Connectors page) and in the <strong>Configurations&nbsp;</strong> tab enter the required configuration details:&nbsp;</p>
<table border=1><thead><tr><th>Parameter<br></th><th>Description<br></th></tr></thead><tbody><tr><td>Server URL<br></td><td>URL of the Forcepoint SMC server to which you will connect and perform automated operations.<br>
<tr><td>API Key<br></td><td>API Key of the Forcepoint SMC endpoint server to connect and perform the automated operations.<br>
<tr><td>API Version<br></td><td>API Version of the Forcepoint SMC endpoint server to connect and perform the automated operations.<br>
<tr><td>Verify SSL<br></td><td>Specifies whether the SSL certificate for the server is to be verified or not. <br/>By default, this option is set as True.<br></td></tr>
</tbody></table>

## Actions supported by the connector
The following automated operations can be included in playbooks and you can also use the annotations to access operations:
<table border=1><thead><tr><th>Function<br></th><th>Description<br></th><th>Annotation and Category<br></th></tr></thead><tbody><tr><td>Create IPList<br></td><td>Create a new IPList object in the Forcepoint SMC server using the specified name, addresses, and comment.<br></td><td>create_iplist <br/>Investigation<br></td></tr>
<tr><td>Get All IPList<br></td><td>Retrieve IPLists from the Forcepoint SMC server, optionally filtered by name or limited by the number of results.<br></td><td>get_all_iplist <br/>Investigation<br></td></tr>
<tr><td>Update IPList<br></td><td>Update an existing IPList in the Forcepoint SMC server with new addresses or modify its settings.<br></td><td>update_iplist <br/>Investigation<br></td></tr>
<tr><td>Delete IPList<br></td><td>Delete an existing IPList from the Forcepoint SMC server using its name.<br></td><td>delete_iplist <br/>Investigation<br></td></tr>
<tr><td>Create Host<br></td><td>Create a new host in the Forcepoint SMC server by specifying its name, IP addresses, and comment.<br></td><td>create_host <br/>Investigation<br></td></tr>
<tr><td>Get All Hosts<br></td><td>Retrieve hosts from the Forcepoint SMC server, optionally filtered by name or limited in number.<br></td><td>get_all_hosts <br/>Investigation<br></td></tr>
<tr><td>Update Host<br></td><td>Update an existing host in the Forcepoint SMC server with new IP addresses, secondary addresses, or comments.<br></td><td>update_host <br/>Investigation<br></td></tr>
<tr><td>Delete Host<br></td><td>Delete an existing host from the Forcepoint SMC server using its name.<br></td><td>delete_host <br/>Investigation<br></td></tr>
<tr><td>Create Domain<br></td><td>Create a new domain in the Forcepoint SMC server by specifying its name and an comment.<br></td><td>create_domain <br/>Investigation<br></td></tr>
<tr><td>Get All Domains<br></td><td>Retrieve domains from the Forcepoint SMC server, optionally filtered by name or limited in number.<br></td><td>get_all_domains <br/>Investigation<br></td></tr>
<tr><td>Delete Domain<br></td><td>Delete an existing domain from the Forcepoint SMC server using its name.<br></td><td>delete_domain <br/>Investigation<br></td></tr>
<tr><td>Create Firewall Policy<br></td><td>Create a new firewall policy in the Forcepoint SMC server by specifying its name and an template.<br></td><td>create_firewall_policy <br/>Investigation<br></td></tr>
<tr><td>Get All Policy Template<br></td><td>Retrieve firewall policy templates from the Forcepoint SMC server, optionally limited in number.<br></td><td>get_all_policy_template <br/>Investigation<br></td></tr>
<tr><td>Get All Firewall Policy<br></td><td>Retrieve all firewall policies from the Forcepoint SMC server, optionally limited in number.<br></td><td>get_all_firewall_policy <br/>Investigation<br></td></tr>
<tr><td>Delete Firewall Policy<br></td><td>Delete an existing firewall policy from the Forcepoint SMC server using its name.<br></td><td>delete_firewall_policy <br/>Investigation<br></td></tr>
<tr><td>Create Rule<br></td><td>Create a new firewall rule under a specified firewall policy in the Forcepoint SMC server.<br></td><td>create_rule <br/>Investigation<br></td></tr>
<tr><td>Get All Rules<br></td><td>Retrieve all firewall rules under a specified firewall policy from the Forcepoint SMC server.<br></td><td>get_all_rules <br/>Investigation<br></td></tr>
<tr><td>Update Rule<br></td><td>Update an existing firewall rule under a specified firewall policy in the Forcepoint SMC server. You can modify attributes like source/destination, action, IP version, and comments.<br></td><td>update_rule <br/>Investigation<br></td></tr>
<tr><td>Delete Rule<br></td><td>Delete an existing firewall rule under a specified firewall policy from the Forcepoint SMC server.<br></td><td>delete_rule <br/>Investigation<br></td></tr>
</tbody></table>

### operation: Create IPList
#### Input parameters
<table border=1><thead><tr><th>Parameter<br></th><th>Description<br></th></tr></thead><tbody><tr><td>IPList Name<br></td><td>Specify a unique name for the IPList to be created on the Forcepoint SMC server.<br>
</td></tr><tr><td>IPList Addresses<br></td><td>Specify a comma-separated list of IP addresses to include in the IPList.<br>
</td></tr><tr><td>Comment<br></td><td>Specify an optional comment to describe the purpose or usage of the IPList.<br>
</td></tr></tbody></table>

#### Output

 The output contains a non-dictionary value.

### operation: Get All IPList
#### Input parameters
<table border=1><thead><tr><th>Parameter<br></th><th>Description<br></th></tr></thead><tbody><tr><td>IPList Name<br></td><td>Specify the name of the IPList to retrieve. If not provided, all IPLists are returned.<br>
</td></tr><tr><td>Limit<br></td><td>Specify the maximum number of IPLists to retrieve. By default, it set as 50.<br>
</td></tr><tr><td>Fetch All Results<br></td><td>Enable this option to retrieve all available IPLists without applying a limit.<br>
</td></tr></tbody></table>

#### Output

 The output contains a non-dictionary value.

### operation: Update IPList
#### Input parameters
<table border=1><thead><tr><th>Parameter<br></th><th>Description<br></th></tr></thead><tbody><tr><td>IPList Name<br></td><td>Specify the name of the IPList you want to update.<br>
</td></tr><tr><td>IPList Addresses<br></td><td>Specify a comma-separated list of IP addresses to add to or update in the IPList.<br>
</td></tr><tr><td>Is Override<br></td><td>Select this option to replace the existing IPList addresses with the new ones provided, instead of appending.<br>
</td></tr></tbody></table>

#### Output

 The output contains a non-dictionary value.

### operation: Delete IPList
#### Input parameters
<table border=1><thead><tr><th>Parameter<br></th><th>Description<br></th></tr></thead><tbody><tr><td>IPList Name<br></td><td>Specify the name of the IPList you want to delete.<br>
</td></tr></tbody></table>

#### Output

 The output contains a non-dictionary value.

### operation: Create Host
#### Input parameters
<table border=1><thead><tr><th>Parameter<br></th><th>Description<br></th></tr></thead><tbody><tr><td>Host Name<br></td><td>Specify a unique name for the host to be created.<br>
</td></tr><tr><td>IPV4 Address<br></td><td>Specify the IPv4 address of the host. Either IPv4 or IPv6 must be specified.<br>
</td></tr><tr><td>IPV6 Address<br></td><td>Specify the IPv6 address of the host. Either IPv4 or IPv6 must be specified.<br>
</td></tr><tr><td>Secondary Addresses<br></td><td>Specify a comma-separated list of secondary IP addresses for the host.<br>
</td></tr><tr><td>Comment<br></td><td>Add an optional comment to describe the host or its purpose.<br>
</td></tr></tbody></table>

#### Output

 The output contains a non-dictionary value.

### operation: Get All Hosts
#### Input parameters
<table border=1><thead><tr><th>Parameter<br></th><th>Description<br></th></tr></thead><tbody><tr><td>Host Name<br></td><td>Specify the name of the host to retrieve. If left blank, all hosts will be returned.<br>
</td></tr><tr><td>Limit<br></td><td>Specify the maximum number of hosts to retrieve. By default, it set as 50.<br>
</td></tr><tr><td>Fetch All Results<br></td><td>Enable this option to retrieve all hosts without applying a limit.<br>
</td></tr></tbody></table>

#### Output

 The output contains a non-dictionary value.

### operation: Update Host
#### Input parameters
<table border=1><thead><tr><th>Parameter<br></th><th>Description<br></th></tr></thead><tbody><tr><td>Host Name<br></td><td>Specify the name of the host to update.<br>
</td></tr><tr><td>IPV4 Address<br></td><td>Specify the updated IPv4 address for the host. Either IPv4 or IPv6 must be specified.<br>
</td></tr><tr><td>IPV6 Address<br></td><td>Specify the updated IPv6 address for the host. Either IPv4 or IPv6 must be specified.<br>
</td></tr><tr><td>Secondary Addresses<br></td><td>Specify a comma-separated list of secondary IP addresses for the host<br>
</td></tr><tr><td>Comment<br></td><td>Update or add an optional comment describing the host or its purpose.<br>
</td></tr></tbody></table>

#### Output

 The output contains a non-dictionary value.

### operation: Delete Host
#### Input parameters
<table border=1><thead><tr><th>Parameter<br></th><th>Description<br></th></tr></thead><tbody><tr><td>Host Name<br></td><td>Specify the name of the host to delete.<br>
</td></tr></tbody></table>

#### Output

 The output contains a non-dictionary value.

### operation: Create Domain
#### Input parameters
<table border=1><thead><tr><th>Parameter<br></th><th>Description<br></th></tr></thead><tbody><tr><td>Domain Name<br></td><td>Specify a unique name for the domain to be created.<br>
</td></tr><tr><td>Comment<br></td><td>Add an optional comment to describe the domain or its purpose.<br>
</td></tr></tbody></table>

#### Output

 The output contains a non-dictionary value.

### operation: Get All Domains
#### Input parameters
<table border=1><thead><tr><th>Parameter<br></th><th>Description<br></th></tr></thead><tbody><tr><td>Domain Name<br></td><td>Specify the name of the domain to retrieve. If left blank, all domains will be returned.<br>
</td></tr><tr><td>Limit<br></td><td>Specify the maximum number of domains to retrieve. By default, it set as 50.<br>
</td></tr><tr><td>Fetch All Results<br></td><td>Enable this option to retrieve all domains without applying a limit.<br>
</td></tr></tbody></table>

#### Output

 The output contains a non-dictionary value.

### operation: Delete Domain
#### Input parameters
<table border=1><thead><tr><th>Parameter<br></th><th>Description<br></th></tr></thead><tbody><tr><td>Domain Name<br></td><td>Specify the name of the domain to delete.<br>
</td></tr></tbody></table>

#### Output

 The output contains a non-dictionary value.

### operation: Create Firewall Policy
#### Input parameters
<table border=1><thead><tr><th>Parameter<br></th><th>Description<br></th></tr></thead><tbody><tr><td>Policy Name<br></td><td>Specify a unique name for the firewall policy to be created.<br>
</td></tr><tr><td>Template<br></td><td>Specify a template to use as a base for the new firewall policy.<br>
</td></tr></tbody></table>

#### Output

 The output contains a non-dictionary value.

### operation: Get All Policy Template
#### Input parameters
<table border=1><thead><tr><th>Parameter<br></th><th>Description<br></th></tr></thead><tbody><tr><td>Limit<br></td><td>Specify the maximum number of policy templates to retrieve. By default, it set as 50.<br>
</td></tr><tr><td>Fetch All Results<br></td><td>Enable this option to retrieve all policy templates without applying a limit.<br>
</td></tr></tbody></table>

#### Output

 The output contains a non-dictionary value.

### operation: Get All Firewall Policy
#### Input parameters
<table border=1><thead><tr><th>Parameter<br></th><th>Description<br></th></tr></thead><tbody><tr><td>Limit<br></td><td>Specify the maximum number of firewall policies to retrieve. By default, it set as 50.<br>
</td></tr><tr><td>Fetch All Results<br></td><td>Enable this option to retrieve all firewall policies without applying a limit.<br>
</td></tr></tbody></table>

#### Output

 The output contains a non-dictionary value.

### operation: Delete Firewall Policy
#### Input parameters
<table border=1><thead><tr><th>Parameter<br></th><th>Description<br></th></tr></thead><tbody><tr><td>Policy Name<br></td><td>Specify the name of the firewall policy to delete.<br>
</td></tr></tbody></table>

#### Output

 The output contains a non-dictionary value.

### operation: Create Rule
#### Input parameters
<table border=1><thead><tr><th>Parameter<br></th><th>Description<br></th></tr></thead><tbody><tr><td>Policy Name<br></td><td>Specify the name of the firewall policy under which the rule will be created.<br>
</td></tr><tr><td>Rule Name<br></td><td>Specify a unique name for the new firewall rule.<br>
</td></tr><tr><td>IP Version<br></td><td>Specify the IP version for the rule (V4 or V6).<br>
</td></tr><tr><td>Source IPList<br></td><td>Specify a comma-separated list of source IP for the rule.<br>
</td></tr><tr><td>Source Host<br></td><td>Specify a comma-separated list of source host for the rule.<br>
</td></tr><tr><td>Source Domain<br></td><td>Specify a comma-separated list of source domain for the rule.<br>
</td></tr><tr><td>Destination IPList<br></td><td>Specify a comma-separated list of destination IP for the rule.<br>
</td></tr><tr><td>Destination Host<br></td><td>Specify a comma-separated list of destination host for the rule.<br>
</td></tr><tr><td>Destination Domain<br></td><td>Specify a comma-separated list of destination domain for the rule.<br>
</td></tr><tr><td>Action<br></td><td>Specify the action for the rule, such as allow, continue, discard, refuse, enforce_vpn, apply_vpn, forward_vpn, blacklist, forced_next_hop.<br>
</td></tr><tr><td>Comment<br></td><td>Add an optional comment to describe the purpose of the rule.<br>
</td></tr></tbody></table>

#### Output

 The output contains a non-dictionary value.

### operation: Get All Rules
#### Input parameters
<table border=1><thead><tr><th>Parameter<br></th><th>Description<br></th></tr></thead><tbody><tr><td>Policy Name<br></td><td>Specify the name of the firewall policy for which to retrieve rules.<br>
</td></tr></tbody></table>

#### Output

 The output contains a non-dictionary value.

### operation: Update Rule
#### Input parameters
<table border=1><thead><tr><th>Parameter<br></th><th>Description<br></th></tr></thead><tbody><tr><td>Policy Name<br></td><td>Specify the name of the firewall policy containing the rule to update.<br>
</td></tr><tr><td>Rule Name<br></td><td>Specify the name of the rule to update.<br>
</td></tr><tr><td>IP Version<br></td><td>Specify the IP version for the rule (V4 or V6).<br>
</td></tr><tr><td>Is Override<br></td><td>Check this box to override existing rule settings with the updated values.<br>
</td></tr><tr><td>Source IPList<br></td><td>Specify the comma-separated list of source IP for the rule to update.<br>
</td></tr><tr><td>Source Host<br></td><td>Specify the comma-separated list of source host for the rule to update.<br>
</td></tr><tr><td>Source Domain<br></td><td>Specify the comma-separated list of source domain for the rule to update.<br>
</td></tr><tr><td>Destination IPList<br></td><td>Specify the comma-separated list of destination IPList for the rule to update.<br>
</td></tr><tr><td>Destination Host<br></td><td>Specify the comma-separated list of destination host for the rule to update.<br>
</td></tr><tr><td>Destination Domain<br></td><td>Specify the comma-separated list of destination domain for the rule to update.<br>
</td></tr><tr><td>Action<br></td><td>Specify the action for the rule, such as allow, continue, discard, refuse, enforce_vpn, apply_vpn, forward_vpn, blacklist, forced_next_hop.<br>
</td></tr><tr><td>Comment<br></td><td>Specify the comment describing the rule to update.<br>
</td></tr></tbody></table>

#### Output

 The output contains a non-dictionary value.

### operation: Delete Rule
#### Input parameters
<table border=1><thead><tr><th>Parameter<br></th><th>Description<br></th></tr></thead><tbody><tr><td>Policy Name<br></td><td>Specify the name of the firewall policy containing the rule to delete.<br>
</td></tr><tr><td>Rule Name<br></td><td>Specify the name of the firewall rule to delete.<br>
</td></tr><tr><td>IP Version<br></td><td>Specify the IP version of the rule to delete (V4 or V6).<br>
</td></tr></tbody></table>

#### Output

 The output contains a non-dictionary value.

## Included playbooks
The `Sample - Forcepoint NGFW SMC - 1.0.0` playbook collection comes bundled with the Forcepoint NGFW SMC connector. These playbooks contain steps using which you can perform all supported actions. You can see bundled playbooks in the **Automation** > **Playbooks** section in FortiSOAR&trade; after importing the Forcepoint NGFW SMC connector.

- Create IPList
- Get All IPList
- Update IPList
- Delete IPList
- Create Host
- Get All Hosts
- Update Host
- Delete Host
- Create Domain
- Get All Domains
- Delete Domain
- Create Firewall Policy
- Get All Policy Template
- Get All Firewall Policy
- Delete Firewall Policy
- Create Rule
- Get All Rules
- Update Rule
- Delete Rule

---

**Note**: If you are planning to use any of the sample playbooks in your environment, ensure that you clone those playbooks and move them to a different collection, since the sample playbook collection gets deleted during connector upgrade and delete.

---
