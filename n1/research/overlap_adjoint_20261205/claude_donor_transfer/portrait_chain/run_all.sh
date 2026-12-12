#!/bin/zsh
# usage: ./run_all.sh <donor local copy dir containing src/ and ext/>   (run from this folder)
D=$1
TG=(YM/CF/Peaks/Elysian.lean:33 YM/CF/Peaks/Elysian.lean:44 YM/CF/Peaks/Elysian.lean:63 YM/CF/Peaks/Mantle.lean:46 YM/CF/Sedge/Path.lean:11 YM/CF/Paige/Bound.lean:16 YM/CF/Paige/Bound.lean:26 YM/CF/Kennel/Dove.lean:24 YM/CF/Kennel/Dove.lean:34 YM/CF/Hype/Rona.lean:92 YM/CF/Hype/Rome.lean:120 YM/CF/Oath/Chili.lean:80 YM/CF/Oath/Chili.lean:100 YM/CF/Haro/Chord.lean:39 YM/CF/Proa/Lily.lean:38 YM/CF/Urn/Glass.lean:26)
MK=('\.AlongC\b' '\.cap\b' '\.chart\b' '\.sp\b' '\bprop_L\b' '\bre_k\b' '\bmassive\b' '\bjoined\b' '\bcourt\b' '\bmarginH\b' '\bpeach\b' '\bSpanX\b' '\.pay\b' '\bwaver\b')
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
PG=YM/CF/Vp929/Stage/Forecast.lean:127
PT=YM/CF/Vp929/Stage/Forecast.lean:108
W37_NO_AMB=1 ./run_guard.sh pg_unamb python3 -I -B w37_fwd.py pg_unamb.json $D/src $D/ext -- $PG -- $MK -- $TG
W37_FRONTIER=1 ./run_guard.sh pg_amb python3 -I -B w37_fwd.py pg_amb.json $D/src $D/ext -- $PG -- $MK -- $TG
W37_DECIDE=decide.tsv W37_FRONTIER=1 ./run_guard.sh pg_dec python3 -I -B w37_fwd.py pg_dec.json $D/src $D/ext -- $PG -- $MK -- $TG
W37_DECIDE=decide.tsv W37_FRONTIER=1 ./run_guard.sh pt_dec python3 -I -B w37_fwd.py pt_dec.json $D/src $D/ext -- $PT -- $MK -- $TG
