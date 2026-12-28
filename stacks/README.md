# Stacks

The rest of this repository does not depend on a product. A stack is the setup for one set of products: which logs to collect, which vendor rules to turn on, and how agents connect.

| Stack | For |
| --- | --- |
| [elastic-crowdstrike](elastic-crowdstrike/README.md) | Elastic as the SIEM and CrowdStrike Falcon on the endpoints, with Claude as the AI tool |

Keep the ones you use, and delete the others. To add one, create a folder with the same files. `scripts/validate.py` checks them.
