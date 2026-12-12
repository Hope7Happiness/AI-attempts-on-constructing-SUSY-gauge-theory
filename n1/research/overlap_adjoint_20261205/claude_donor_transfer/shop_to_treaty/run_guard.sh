#!/bin/bash
# usage: run_guard.sh tag cmd...   runs cmd under /usr/bin/time -l (log_<tag>.txt, time_<tag>.txt);
# polls every 0.5 s, kills the child above 1900 MB RSS, warns above 1400 MB (guard_<tag>.txt).  (W28 run_guard.sh, 0.5 s polling)
tag=$1; shift
/usr/bin/time -l "$@" > log_$tag.txt 2> time_$tag.txt &
tp=$!
while kill -0 $tp 2>/dev/null; do
  for pid in $(pgrep -P $tp); do
    rss=$(ps -o rss= -p $pid 2>/dev/null | tr -d ' ')
    [ -z "$rss" ] && continue
    mb=$((rss/1024))
    if [ $mb -gt 1900 ]; then kill -9 $pid; echo "KILLED $pid at ${mb}MB" >> guard_$tag.txt
    elif [ $mb -gt 1400 ]; then echo "WARN $pid ${mb}MB" >> guard_$tag.txt; fi
  done
  sleep 0.5
done
wait $tp
echo "exit $? $(grep 'maximum resident' time_$tag.txt)"
