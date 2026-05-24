#!/bin/bash
# RQ3: Impact of TCP segment size (MSS)
# Run on VM2. iperf3 server must be running on VM1.
# Note: GSO is active — kernel aggregates segments regardless of -M value.
# Results reflect real Linux behavior with offloads enabled.

SERVIDOR_DIRETO="192.168.0.100"
SERVIDOR_VXLAN="10.0.0.1"
DIR=~/results/rq3
REPS=5
DURACAO=30

echo "=== RQ3: Segment Size Impact ==="

for modo in direto vxlan; do
  if [ "$modo" = "direto" ]; then IP=$SERVIDOR_DIRETO; else IP=$SERVIDOR_VXLAN; fi
  for mss in 256 512 1024 1400; do
    echo "--- $modo MSS=${mss}B block ---"
    for i in $(seq 1 $REPS); do
      echo "$modo MSS=${mss}B $i/$REPS..."
      mpstat 1 $DURACAO > $DIR/cpu_${modo}_${mss}_${i}.txt &
      iperf3 -c $IP -M $mss -t $DURACAO -J > $DIR/${modo}_mss${mss}_${i}.json
      wait
      sleep 5
    done
  done
  echo "$modo done."
done

echo "=== RQ3 complete ==="