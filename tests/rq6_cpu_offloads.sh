#!/bin/bash
# RQ6: CPU overhead and NIC offload sensitivity
# Run on VM2. iperf3 server must be running on VM1.
# Part 1: offloads ON (default state)
# Part 2: offloads OFF (GSO/TSO disabled on VM2/sender only)

SERVIDOR_DIRETO="192.168.0.100"
SERVIDOR_VXLAN="10.0.0.1"
DIR=~/results/rq6
REPS=5
DURACAO=30

mkdir -p $DIR

echo "=== RQ6: CPU Overhead and NIC Offloads ==="

# Part 1: Offloads ON
echo "--- Part 1: Offloads ON ---"
for modo in direto vxlan; do
  if [ "$modo" = "direto" ]; then IP=$SERVIDOR_DIRETO; else IP=$SERVIDOR_VXLAN; fi
  for i in $(seq 1 $REPS); do
    echo "$modo offloads_on $i/$REPS..."
    mpstat 1 $DURACAO > $DIR/cpu_${modo}_on_${i}.txt &
    iperf3 -c $IP -t $DURACAO -J > $DIR/${modo}_on_${i}.json
    wait
    sleep 5
  done
  echo "$modo done."
done

# Part 2: Offloads OFF (sender/VM2 only)
echo "--- Part 2: Offloads OFF ---"
sudo /usr/sbin/ethtool -K ens224 gso off tso off

for modo in direto vxlan; do
  if [ "$modo" = "direto" ]; then IP=$SERVIDOR_DIRETO; else IP=$SERVIDOR_VXLAN; fi
  for i in $(seq 1 $REPS); do
    echo "$modo offloads_off $i/$REPS..."
    mpstat 1 $DURACAO > $DIR/cpu_${modo}_off_${i}.txt &
    iperf3 -c $IP -t $DURACAO -J > $DIR/${modo}_off_${i}.json
    wait
    sleep 5
  done
  echo "$modo done."
done

# Restore offloads
sudo /usr/sbin/ethtool -K ens224 gso on tso on
echo "Offloads restored."

echo "=== RQ6 complete ==="