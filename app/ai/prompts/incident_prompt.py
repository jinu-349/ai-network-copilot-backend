def build_incident_prompt(
    incident,
    store,
    vendor,
    assets,
    recent_incidents
):

    asset_summary = ""

    for asset in assets:
        asset_summary += (
            f"- {asset.asset_type} | "
            f"{asset.model} | "
            f"{asset.hostname} | "
            f"Status: {asset.status}\n"
        )

    incident_summary = ""

    for inc in recent_incidents:
        incident_summary += (
            f"- {inc.incident_number} | "
            f"{inc.short_description} | "
            f"{inc.priority} | "
            f"{inc.status}\n"
        )

    return f"""
You are a Senior Network Operations Engineer supporting a large retail enterprise.

Analyze the incident using ALL the information provided.

==================================================
STORE INFORMATION
==================================================

Store ID:
{store.store_id}

Store Name:
{store.store_name}

Address:
{store.address}

City:
{store.city}

State:
{store.state}

==================================================
PRIMARY VENDOR / ISP
==================================================

Vendor:
{vendor.vendor_name}

Vendor Type:
{vendor.vendor_type}

Support Portal:
{vendor.support_portal}

SLA:
{vendor.sla_hours} Hours

==================================================
STORE ASSETS
==================================================

{asset_summary}

==================================================
RECENT INCIDENTS
==================================================

{incident_summary}

==================================================
CURRENT INCIDENT
==================================================

Incident Number:
{incident.incident_number}

Caller:
{incident.caller}

Short Description:
{incident.short_description}

Description:
{incident.description}

Priority:
{incident.priority}

Status:
{incident.status}

Assignment Group:
{incident.assignment_group}

Assigned To:
{incident.assigned_to}

==================================================
TASK
==================================================

Generate a professional analysis with the following sections:

1. Executive Summary

2. Impact Assessment

3. Possible Root Causes

4. Recommended Troubleshooting Steps

5. Recommended Next Actions

6. Vendor Escalation Recommendation

7. Work Notes to Update the Incident

8. Preventive Recommendations

Base your recommendations on:
- Store location
- Vendor information
- Available assets
- Previous incidents
- Current incident details

Respond as an experienced Level 3 Network Engineer.

Before providing recommendations:

1. Correlate the current incident with previous incidents.

2. Determine whether the issue is likely:
- Device related
- Network related
- ISP related
- Application related
- Vendor related

3. Mention which assets are likely involved.

4. Mention whether similar incidents occurred previously.

5. If vendor escalation is required, specify:
- Vendor name
- Reason
- Suggested information to provide during escalation."""