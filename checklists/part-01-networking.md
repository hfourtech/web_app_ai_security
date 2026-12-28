# Checklist: networking

From [Part 1: What Really Happens When Your Browser (or Agent) Talks to a Server](https://h4te.ch/blog/security-networking-basics#do-this-now). To track progress, paste this list into a GitHub issue, where the boxes can be ticked.

**Agents and outbound traffic**

- [ ] **Agents and URL-fetching services have an outbound allowlist.**
  *Check:* from inside that environment, a request to a domain that isn't listed fails.
- [ ] **Network commands need approval**, or run in a sandbox with no network: `curl`, `wget`, `ping`, `nslookup`, `dig`, `git push`.
  *Check:* none of them are in your agent's auto-approve list.
- [ ] **AI chat interfaces you build don't load remote images or links automatically**, or load them only from an allowlist.
  *Check:* a reply containing a remote image makes no request in the browser's network tab.

**Code**

- [ ] **URLs from users or models are checked after DNS resolution**, in every address form including IPv6, and again on each redirect.
  *Check:* your tests cover `localhost`, a private address, `169.254.169.254` and a redirect to one of them.
- [ ] **No disabled TLS certificate checks**, and TLS 1.2 or newer everywhere.
  *Check:* this finds nothing you can't explain:
  ```bash
  grep -rnE "verify=False|rejectUnauthorized: *false|InsecureSkipVerify: *true|curl -k|--insecure" .
  ```

**Infrastructure**

- [ ] **Cloud metadata is blocked for workloads that don't need it**, and AWS instances require IMDSv2.
  *Check:* every instance shows `required`, in each region you use:
  ```bash
  aws ec2 describe-instances \
    --query "Reservations[].Instances[].[InstanceId, MetadataOptions.HttpTokens]" \
    --output table
  ```
- [ ] **Internal services listen only on `localhost` or a private network.**
  *Check:* a scan of your own public IPs shows only the ports you expect.
- [ ] **DNS lookups are logged**, with alerts for very long or random-looking subdomains and sudden spikes to a new domain.
