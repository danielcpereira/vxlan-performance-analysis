#!/bin/bash
# RQ5: Parallel stream scalability — Direct vs VXLAN
# Run on VM2. iperf3 server must be running on VM1.
# iperf3 3.16+ required for proper multi-thread parallel streams.

SERVIDOR_DIRETO="192.168.0.100"
SERVIDOR_VXLAN="10.0.0.1"
DIR=~/results/rq5
REPS=5
DURACAO=30

mkdir -p $DIR

echo "=== RQ5: Parallel Stream Scalability ==="

for modo in direto vxlan; do
  if [ "$modo" = "direto" ]; then IP=$SERVIDOR_DIRETO; else IP=$SERVIDOR_VXLAN; fi
  for streams in 1 2 4 8; do
    echo "--- $modo P=${streams} block ---"
    for i in $(seq 1 $REPS); do
      echo "$modo P=${streams} rep=$i/$REPS..."
      mpstat 1 $DURACAO > $DIR/cpu_${modo}_P${streams}_${i}.txt &
      iperf3 -c $IP -P $streams -t $DURACAO -J > $DIR/${modo}_P${streams}_${i}.json
      wait
      sleep 5
    done
  done
  echo "$modo done."
done

echo "=== RQ5 complete ==="