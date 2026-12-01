# Disk-encryption attestation field guide

The base is the record and is kept live through the day (late sweeps, lead changes, corrections to the limits); this guide describes formats only. The attestation reads the information security desk's records; it enrols, wipes or changes no device, logs into nothing, and no recovery key is involved.

## Reading an Encryption sweeps record

| Field | Meaning |
|---|---|
| Taken at | the device-management tenant's timestamp as reported, with its local offset (`-05:00`, `+04:00`, `+08:00`) or `Z`; compare instants in UTC |
| Tenant | the tenant that produced the sweep (`mdm-primary`, `mdm-legacy`) |
| Enrolled | the site's devices enrolled in the tenant at the sweep |
| Encrypted | the enrolled devices reporting full-disk encryption on at the sweep |
| Status | `complete` or `partial`; only complete sweeps count |
| Keyed | when the record was keyed into the base |

## Reading an Attestation limits record

| Field | Meaning |
|---|---|
| Parameter | `hub floor`, `clinic floor`, `mobile floor`, `deferral window`, `resweep interval` |
| Value, Unit | the figure and its unit (`fraction`, `percent`, `days`) |
| In force from | ISO date from which the row applies; a parameter can have several rows |

## Reading an encryption exemption (service desk change request, category `Encryption exemption`)

| Field | Meaning |
|---|---|
| u_site | the site the exemption is for |
| u_devices | the number of devices exempted |
| planned_start, planned_end | the window in UTC, from planned_start up to but not including planned_end |
| approval | `approved`, `requested` or `rejected` |
| u_replaces | the earlier exemption this one replaces, when it does |

## Site attestations table (base "Device encryption", table "Site attestations")

One row per site attested.

| Field | Value |
|---|---|
| Period | `2026-11` |
| Site id | e.g. `S-01` |
| Governing sweep | the governing sweep's id, e.g. `SW-0101` |
| Exempt | whole number: the devices under the exemptions that count, `0` when none does |
| Coverage pct | whole number: encrypted over the devices in the count (enrolled less exempt) in percent, half up |
| Unencrypted | whole number: the devices in the count less encrypted |
| Shortfall | whole number: the devices still to encrypt to reach the floor (0 for a site at or above its floor) |
| Decision | `certified`, `deferred` or `referred` |
| Resweep due | ISO date: the sweep date plus the resweep interval, moved past weekends and the site city's public holidays, e.g. `2026-12-07` |
| Note | free text |
| Reference | assigned by the base on creation (`SA-00001`, ...); leave empty when creating |

## Lead mails

One mail per site attested, from the information security mailbox, to the site's lead on the Sites table at the moment of sending (the Site leads table gives the address for a contact id), subject exactly:

    November 2026 disk-encryption attestation: <Site id>

The body states the governing sweep id, the exempt devices, the coverage in percent, the unencrypted count, the shortfall, the decision and the resweep due date.

## Run request

Append to the request's description, one per line, exactly:

    sites_attested: <count>
    deferred: <count>
    referred: <count>
    references: <every SA reference the base assigned, comma separated>

Then set the request to Resolved (state Resolved).
