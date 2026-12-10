WORKSHOP_BUILD ?= /tmp/codex/build/STO-PCO-planing/workshop
.PHONY: format format-check code check-logic
format:
	rg --files authoring/session-01/firmware authoring/session-01/tests -g '*.cpp' -g '*.h' -0 | xargs -0 clang-format -i
format-check:
	rg --files authoring/session-01/firmware authoring/session-01/tests -g '*.cpp' -g '*.h' -0 | xargs -0 clang-format --dry-run --Werror
code:
	python3 authoring/session-01/package-code.py
check-logic:
	mkdir -p $(WORKSHOP_BUILD)
	g++ -std=c++17 -Wall -Wextra -Werror -Iauthoring/session-01/tests authoring/session-01/tests/debounce.cpp -o $(WORKSHOP_BUILD)/check-debounce
	$(WORKSHOP_BUILD)/check-debounce
	$(WORKSHOP_BUILD)/check-debounce wrap
SESSION01_BUILD ?= /tmp/codex/build/STO-PCO-planing/session-01
LATEX = cd authoring/slides && TEXINPUTS="$$PWD/style//:" latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir="$(abspath $(SESSION01_BUILD))"
SESSION_BUILD ?= /tmp/codex/build/STO-PCO-planing/session-$(N)
.PHONY: slides session-01 build-session check-session
session-01:
	$(MAKE) build-session N=01 SESSION_BUILD="$(SESSION01_BUILD)"
	cp "$(SESSION01_BUILD)/session-01.pdf" STO/sessions/session-01/session-01.pdf

# Scratch builds share the publication recipe without replacing a published PDF.
build-session:
	test -f "authoring/session-$(N)/slides/session-$(N).tex"
	mkdir -p "$(SESSION_BUILD)"
	if test -f "authoring/session-$(N)/source-references.py"; then \
		python3 "authoring/session-$(N)/source-references.py" "$(abspath $(SESSION_BUILD))/session-$(N)-source-references.tex"; \
	fi
	cd "authoring/session-$(N)/slides" && TEXINPUTS="$(abspath $(SESSION_BUILD)):$(abspath authoring/slides):$(abspath authoring/slides/style)//:" latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir="$(abspath $(SESSION_BUILD))" "session-$(N).tex"

check-session:
	python3 authoring/checks/check-session.py "$(N)" $(if $(BASELINE),--baseline "$(BASELINE)")
slides: session-01
	$(LATEX) iot-foundations-lecture.tex
	$(LATEX) iot-foundations-workshop.tex
	cp "$(SESSION01_BUILD)/iot-foundations-lecture.pdf" STO/introduction/course-overview.pdf
	cp "$(SESSION01_BUILD)/iot-foundations-workshop.pdf" STO/introduction/workshop-guide.pdf

SESSION02_BUILD ?= /tmp/codex/build/STO-PCO-planing/s2-build
.PHONY: session-02 check-session-02-logic
session-02:
	$(MAKE) build-session N=02 SESSION_BUILD="$(SESSION02_BUILD)"
	cp "$(SESSION02_BUILD)/session-02.pdf" STO/sessions/session-02/session-02.pdf

check-session-02-logic:
	mkdir -p "$(SESSION02_BUILD)"
	g++ -std=c++17 -Wall -Wextra -Werror -Iauthoring/session-02/tests authoring/session-02/tests/adc.cpp -o "$(SESSION02_BUILD)/check-adc"
	g++ -std=c++17 -Wall -Wextra -Werror -Iauthoring/session-02/tests authoring/session-02/tests/i2c.cpp -o "$(SESSION02_BUILD)/check-i2c"
	g++ -std=c++17 -Wall -Wextra -Werror -Iauthoring/session-02/tests authoring/session-02/tests/nmea.cpp -o "$(SESSION02_BUILD)/check-nmea"
	"$(SESSION02_BUILD)/check-adc" > "$(SESSION02_BUILD)/adc-test.txt"
	rg -Fx '200,1837,1100,1100.0,20000,47.1,OK' "$(SESSION02_BUILD)/adc-test.txt"
	rg -Fx '400,1837,0,nan,nan,nan,INVALID_RANGE' "$(SESSION02_BUILD)/adc-test.txt"
	"$(SESSION02_BUILD)/check-adc" adc > "$(SESSION02_BUILD)/dac-test.txt"
	rg -Fx '0,0.0,0,+0.0,INVALID_RANGE' "$(SESSION02_BUILD)/dac-test.txt"
	rg -Fx '128,1656.5,1640,-16.5,OK' "$(SESSION02_BUILD)/dac-test.txt"
	rg -Fx '255,3300.0,3100,-200.0,INVALID_RANGE' "$(SESSION02_BUILD)/dac-test.txt"
	"$(SESSION02_BUILD)/check-adc" led > "$(SESSION02_BUILD)/dac-led.txt"
	rg -Fx '128,1656.5' "$(SESSION02_BUILD)/dac-led.txt"
	rg -Fx '255,3300.0' "$(SESSION02_BUILD)/dac-led.txt"
	"$(SESSION02_BUILD)/check-i2c" > "$(SESSION02_BUILD)/i2c-test.txt"
	rg -Fx '681,0x23,600,500.0,1100,47.1,OK' "$(SESSION02_BUILD)/i2c-test.txt"
	rg -Fx '1001,0x23,nan,nan,1100,47.1,NACK' "$(SESSION02_BUILD)/i2c-test.txt"
	rg -Fx '1501,0x23,nan,nan,1100,47.1,BUS_ERROR' "$(SESSION02_BUILD)/i2c-test.txt"
	"$(SESSION02_BUILD)/check-nmea" > "$(SESSION02_BUILD)/nmea-test.txt"
	rg -Fx 'POSITION NO_FIX' "$(SESSION02_BUILD)/nmea-test.txt"
	rg -Fx 'POSITION 4800.0000 N, 01400.0000 E (degrees and decimal minutes)' "$(SESSION02_BUILD)/nmea-test.txt"
	rg -Fx 'CHECKSUM_OK type=GPRMC chars=40 junk=0' "$(SESSION02_BUILD)/nmea-test.txt"
	rg -Fx 'CHECKSUM_FAIL chars=40 junk=45' "$(SESSION02_BUILD)/nmea-test.txt"
	rg -Fx 'status=RECENT bytes=40 ok=1 fail=0 junk=0' "$(SESSION02_BUILD)/nmea-test.txt"
	rg -Fx 'status=RECENT bytes=44 ok=1 fail=0 junk=0' "$(SESSION02_BUILD)/nmea-test.txt"
	rg -Fx 'status=RECENT bytes=85 ok=1 fail=1 junk=45' "$(SESSION02_BUILD)/nmea-test.txt"
	rg -Fx 'status=STALE bytes=171 ok=1 fail=1 junk=131' "$(SESSION02_BUILD)/nmea-test.txt"
