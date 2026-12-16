# COST.md - Azure AKS Monthly Cost Estimate

## 1. Deployment assumptions

This estimate represents the Churn Prediction API deployment
running continuously on Azure Kubernetes Service (AKS).

- Region: UAE North
- Pricing model: Pay-as-you-go
- Monthly hours: 730
- AKS tier: Free
- Worker nodes: 2
- VM size: Standard_D2s_v5
- CPU per node: 2 vCPUs
- Memory per node: 8 GiB
- Application replicas: 2 minimum, 5 maximum
- OS disks: 2 Standard SSD E10 (128 GiB each)
- Networking: One Standard Load Balancer and one public IPv4.

## 2. Monthly cost calculation

| Resource | Quantity | Unit price | Monthly cost |
|---|---:|---:|---:|
| Standard_D2s_v5 VM | 2 | $0.118/hour | $172.28 |
| Standard SSD E10 | 2 | $13.14/month | $26.28 |
| Standard Load Balancer | 1 | $0.025/hour | $18.25 |
| Standard Public IPv4 | 1 | $0.005/hour | $3.65 |
| AKS Free tier management | 1 | $0.00 | $0.00 |
| **Total** | | | **$220.46** |

## 3. Calculation methodology

VM cost:

2 × $0.118 × 730 = $172.28/month

Disk cost:

2 × $13.14 = $26.28/month

Load Balancer cost:

$0.025 × 730 = $18.25/month

Public IP cost:

$0.005 × 730 = $3.65/month

Total monthly estimated cost:

$172.28 + $26.28 + $18.25 + $3.65 = $220.46

## 4. Cost considerations

The Horizontal Pod Autoscaler scales the application
from 2 to 5 replicas without necessarily increasing
the number of worker nodes.

Prometheus and Grafana are self-hosted inside the
Kubernetes cluster. Their resource consumption is
covered by the worker node compute capacity.

The estimate excludes:
- Taxes and contractual discounts.
- Load Balancer data processing charges.
- Internet bandwidth exceeding the free allowance.
- Additional nodes or storage.
- Optional managed monitoring services.

Azure provides the first 100 GB of internet egress
per month free. Additional traffic is billed according
to the applicable regional bandwidth rates.

Each additional Standard_D2s_v5 node with one
128 GiB Standard SSD E10 disk would add approximately
$99.28 per month.

## 5. Conclusion

The estimated monthly infrastructure cost for the
Churn Prediction API deployment on AKS is:

**$220.46 per month.**

This configuration provides sufficient baseline
capacity for the educational workload, while allowing
the application to scale horizontally from 2 to 5 pods.

The estimate uses public retail prices and may vary
according to Azure region, actual resource usage,
and pricing changes.

## 6. References

1. Microsoft Azure. AKS Pricing:
https://azure.microsoft.com/en-us/pricing/details/kubernetes-service/

2. Microsoft Learn. AKS Pricing Tiers:
https://learn.microsoft.com/en-us/azure/aks/free-standard-pricing-tiers

3. Azure VM Standard_D2s_v5 Pricing:
https://cld2day.com/tools/azure-vm/standard_d2s_v5

4. Azure Standard SSD Pricing:
https://pcr.cloud-mercato.com/providers/azure/volumes/None%3AStandardSSD_LRS

5. Azure Load Balancer Pricing:
https://comparecloudservices.com/providers/microsoft-azure/services/azure-load-balancer/pricing

6. Microsoft Azure. Public IP Pricing:
https://azure.microsoft.com/en-us/pricing/details/ip-addresses/

7. Microsoft Azure. Bandwidth Pricing:
https://azure.microsoft.com/en-us/pricing/details/bandwidth/

Pricing reference date: December 16, 2026.
All prices are in USD.
