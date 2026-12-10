# Session 2 host checks

From the repository root, run `make check-session-02-logic`. The host build
uses small Arduino and Wire stand-ins to exercise the shipped ADC and BH1750
conversion paths and check the NMEA parser. Electrical behaviour and timing
remain physical rehearsal items.
