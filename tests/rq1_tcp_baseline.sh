#!/bin/bash
# RQ1: TCP Baseline — Direct vs VXLAN throughput
# Run on VM2. iperf3 server must be running on VM1.

SERVIDOR_DIRETO="192.168.0.100"
SERVIDOR_VXLAN="10.0.0.1"
DIR=~/results/rq1
REPS=5
DURACAO=30

echo "=== RQ1: Baseline TCP ==="

echo "--- Direct block ---"
for i in $(seq 1 $REPS); do
  echo "Direct $i/$REPS..."
  mpstat 1 $DURACAO > $DIR/cpu_direto_${i}.txt &
  iperf3 -c $SERVIDOR_DIRETO -t $DURACAO -J > $DIR/direto_${i}.json
  wait
  sleep 5
done
echo "Direct done."

echo "--- VXLAN block ---"
for i in $(seq 1 $REPS); do
  echo "VXLAN $i/$REPS..."
  mpstat 1 $DURACAO > $DIR/cpu_vxlan_${i}.txt &
  iperf3 -c $SERVIDOR_VXLAN -t $DURACAO -J > $DIR/vxlan_${i}.json
  wait
  sleep 5
done
echo "VXLAN done."

echo "=== RQ1 complete ==="