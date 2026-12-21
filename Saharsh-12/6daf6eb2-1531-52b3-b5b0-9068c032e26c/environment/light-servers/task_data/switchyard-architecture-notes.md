# Switchyard architecture notes

Switchyard is Brackenridge Freight's parcel routing platform. Each service runs as one deployment in the production namespace of the cluster and reads its configuration (revision, image, queue buffer) from its live entry in the configuration store at start.

- sy-route-planner: Routing team; 3 replicas
- sy-depot-sync: Depots team; 2 replicas
- sy-manifest-api: Documents team; 3 replicas
- sy-rate-quoter: Pricing team; 3 replicas
- sy-slot-allocator: Dock scheduling team; 2 replicas
- sy-notify-relay: Messaging team; 2 replicas
- sy-label-renderer: Labels team; 3 replicas
- sy-tracking-ingest: Tracking team; 4 replicas
- sy-customs-broker: Customs team; 2 replicas
- sy-returns-intake: Returns team; 2 replicas

Non-Switchyard workloads share the production namespace: customer-portal, billing-ledger, warehouse-scanner-gw, web-frontend. They are owned by other teams.
