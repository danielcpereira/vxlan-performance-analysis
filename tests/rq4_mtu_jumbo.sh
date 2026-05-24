#!/bin/bash
# RQ4: Impact of MTU and Jumbo Frames
# Run on VM2. iperf3 server must be running on VM1.
# Requires MTU 9000 on vSwitch and ens224, vxlan10 MTU 8950 (auto).
# Standard MTU results (1500/1450) are reused from RQ1.

SERVIDOR_DIRETO="192.168.0.100"
SERVIDOR_VXLAN="10.0.0.1"
DIR=~/results/rq4
REPS=5
DURACAO=30

mkdir -p $DIR

echo "=== RQ4: MTU and Jumbo Frames ==="

for modo in direto vxlan; do
  if [ "$modo" = "direto" ]; then IP=$SERVIDOR_DIRETO; else IP=$SERVIDOR_VXLAN; fi
  echo "--- $modo Jumbo block ---"
  for i in $(seq 1 $REPS); do
    echo "$modo Jumbo $i/$REPS..."
    mpstat 1 $DURACAO > $DIR/cpu_${modo}_jumbo_${i}.txt &
    iperf3 -c $IP -t $DURACAO -J > $DIR/${modo}_jumbo_${i}.json
    wait
    sleep 5
  done
  echo "$modo done."
done

echo "=== RQ4 complete ==="