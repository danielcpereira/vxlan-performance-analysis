#!/bin/bash
# RQ2: TCP vs UDP overhead comparison
# Run on VM2. iperf3 server must be running on VM1.

SERVIDOR_DIRETO="192.168.0.100"
SERVIDOR_VXLAN="10.0.0.1"
DIR=~/results/rq2
REPS=5
DURACAO=30

echo "=== RQ2: TCP vs UDP ==="

for modo in direto vxlan; do
  if [ "$modo" = "direto" ]; then IP=$SERVIDOR_DIRETO; else IP=$SERVIDOR_VXLAN; fi
  echo "--- $modo UDP block ---"
  for i in $(seq 1 $REPS); do
    echo "$modo UDP $i/$REPS..."
    mpstat 1 $DURACAO > $DIR/cpu_${modo}_${i}.txt &
    iperf3 -c $IP -u -b 20G -t $DURACAO -J > $DIR/${modo}_udp_${i}.json
    wait
    sleep 5
  done
  echo "$modo done."
done

echo "=== RQ2 complete ==="