.DEFAULT_GOAL := help

PYTHON ?= python3

.PHONY: help install apply uninstall restore lint tar deb rpm arch packages clean

help: ## List the available commands
	@awk 'BEGIN { FS = ":.*##" } /^[a-zA-Z0-9_-]+:.*##/ { printf "  %-10s %s\n", $$1, $$2 }' $(MAKEFILE_LIST)

install: ## Install the theme, the icons and the menu applet for the current user
	./install.sh

apply: ## Install and activate the theme and the icons
	./install.sh --apply

uninstall: ## Remove what install put in the home folder
	./uninstall.sh

restore: ## Uninstall and go back to Mint-Y-Dark-Blue
	./uninstall.sh --restore

lint: ## Check the scripts, the packaging tool and the theme files
	bash -n install.sh uninstall.sh packaging/dco-theme-setup
	@if command -v shellcheck >/dev/null; then shellcheck install.sh uninstall.sh packaging/dco-theme-setup; else echo "shellcheck not installed, skipped"; fi
	$(PYTHON) -m py_compile tools/package.py tools/check_theme.py tools/setup_panel.py
	$(PYTHON) tools/check_theme.py

tar: ## Build the generic .tar.gz in dist/
	$(PYTHON) tools/package.py tar

deb: ## Build the .deb in dist/ (Debian, Ubuntu, Linux Mint)
	$(PYTHON) tools/package.py deb

rpm: ## Build the .rpm in dist/ (Fedora; needs rpmbuild)
	$(PYTHON) tools/package.py rpm

arch: ## Build the Arch Linux package in dist/ (needs zstd)
	$(PYTHON) tools/package.py arch

packages: ## Build every package into dist/
	$(PYTHON) tools/package.py all

clean: ## Remove build artifacts
	rm -rf build dist
