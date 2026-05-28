# Environment Configuration

This document describes the full configuration of the testbed used for the VXLAN performance analysis.


## VXLAN Tunnel Configuration

> **Note:** The configuration is non-persistent — it must be re-run after every VM reboot.

### VM1 (run as root)

```bash
ip link add vxlan10 type vxlan id 10 \
    remote 192.168.0.101 \
    local  192.168.0.100 \
    dev ens224 dstport 4789
ip addr add 10.0.0.1/24 dev vxlan10
ip link set vxlan10 up
iperf3 -s -D
```

### VM2 (run as sudo)

```bash
ip link add vxlan10 type vxlan id 10 \
    remote 192.168.0.100 \
    local  192.168.0.101 \
    dev ens224 dstport 4789
ip addr add 10.0.0.2/24 dev vxlan10
ip link set vxlan10 up
```

### Tunnel Parameters

| Parameter | Value |
|---|---|
| VNI | 10 |
| Protocol | UDP |
| Destination port | 4789 (IANA standard) |
| Type | Static unicast point-to-point |
| Bridge interface | None |
| Multicast | None |
| Persistence | Non-persistent (re-run after reboot) |

---

## Jumbo Frames Configuration (RQ4)

### Step 1 — Set ESXi vSwitch MTU to 9000

Change the MTU of `vSwitch_DP` to 9000 in the ESXi web UI.

### Step 2 — Configure both VMs

```bash
# Set underlay interface MTU
ip link set ens224 mtu 9000

# Delete existing tunnel
ip link del vxlan10

# Recreate tunnel (VM1)
ip link add vxlan10 type vxlan id 10 \
    remote 192.168.0.101 \
    local  192.168.0.100 \
    dev ens224 dstport 4789
ip addr add 10.0.0.1/24 dev vxlan10
ip link set vxlan10 up
```

> The overlay interface `vxlan10` will automatically get MTU 8950 (9000 − 50 bytes VXLAN overhead).

### Step 3 — Revert after RQ4

```bash
# Revert vSwitch MTU to 1500 in ESXi web UI first, then:
ip link set ens224 mtu 1500
ip link del vxlan10

# Recreate tunnel with standard MTU (see VXLAN Tunnel Configuration above)
```

---

## NIC Offload Configuration (RQ6)

### Check current offload status

```bash
/usr/sbin/ethtool -k ens224 | grep -E 'tcp-segmentation|generic-segmentation'
```

### Disable offloads (sender VM2 only)

```bash
/usr/sbin/ethtool -K ens224 tso off
/usr/sbin/ethtool -K ens224 gso off
```

### Re-enable offloads

```bash
/usr/sbin/ethtool -K ens224 tso on
/usr/sbin/ethtool -K ens224 gso on
```

> **Note:** Only sender-side (VM2) offloads were disabled. Disabling receiver-side GRO caused VXLAN TCP connectivity failure and was therefore not attempted in production tests.


