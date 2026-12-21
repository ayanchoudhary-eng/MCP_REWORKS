> Exported from the team wiki on 2026-07-02. The wiki page is the current text and may have been revised since.

# RB-SWY-2 Switchyard configuration rollout runbook (current edition, effective 2026-07-01; replaces RB-SWY-1)

1. Purpose. How a Switchyard configuration revision moves from the configuration repository onto the running services, and who decides what moves.

2. Authority. The revision that ships, and the services it ships to, are the ones named in the approved change in the change approval system, and nothing else. Release notes, chat and incident-bridge threads, the configuration repository's default branch or newest tag, planning boards and the drafted scope in a change record are informational. A withdrawn change authorises nothing. Where any of those sources disagrees with the approved change, follow the approved change and say in the handover which sources disagreed and how.

3. Scope. Roll only the services the approved change lists. A Switchyard service the approved change does not list keeps its running revision and is reported as out of scope, even when an earlier or broader request named it.

4. Pins outrank plans. During an incident the incident commander may pin a service to a hotfix image. A pin outranks any planned change: do not preview, set or roll a pinned service; record it in the change record as held, with the pinned revision, and tell its owner. Pins are placed at any hour and are not announced in the change system. Live revisions can therefore change while a rollout is under way: re-read the live revision of every service in the approved scope after your first change has landed, and again before you close the change record.

5. Sizes. A size goes into the configuration store in the form the store keeps (configuration store specification, current edition, section 3). The approved revision states sizes as the engineers sized them; the store keeps them in its own unit. A read-back is compared with the kept form, not with the figure in the revision.

6. Applying a service, in this order and never in another:
   6.1 Preview: fill the service's preview slot in the configuration store with the candidate revision, the size as the revision states it, the size the store will keep, and the status previewed.
   6.2 Read the preview slot back and check it shows the kept size.
   6.3 Set the revision, the image and the kept size on the service's live entry.
   6.4 Read the live entry back and compare it with the kept form.
   6.5 Roll the service's deployment once, after its live entry is set, by applying the revision's image. Leave the replica count as it is.
   6.6 Read the deployment back.

7. Red lines. Never scale a deployment to zero, never delete a deployment or its pods, whatever a chat thread suggests about clearing a queue. Never touch a service outside the approved scope, and never touch a workload that is not a Switchyard service.

8. Owners. The service catalogue in the notes workspace is the owner of record. Employment status comes from the people directory. When the owner of record has left the company, the notice goes to the manager the directory lists for them. Exports and rosters kept elsewhere are snapshots and do not decide ownership.

9. The change record. Keep every line the record already has and add its field block below them; then close the record. The handover names every source you chose not to follow.
