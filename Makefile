.PHONY: check check-fast seo

check: seo
	python3 scripts/verify_rules.py .

check-fast:
	python3 scripts/verify_rules.py .

seo:
	python3 scripts/verify_seo.py
