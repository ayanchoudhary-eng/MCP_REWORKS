# Quota controller notes

The controller reads the Namespace quotas table of the Storage capacity base and applies each row's Quota to its cluster. It stores the value exactly as written; it no longer rewrites it into its own form.

The controller only knows the suffixes Kubernetes knows. It has no idea what the policy says a form spelling means, which is why the desk writes the quota already converted to canonical binary form.

The controller never lowers a quota on its own and never touches pods.
