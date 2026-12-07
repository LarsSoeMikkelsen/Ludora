srpm:
	@if echo "$(spec)" | grep -q "kde-ludora"; then \
		cd $(CURDIR) && \
		tar czf /tmp/kde-ludora-1.7.tar.gz \
			--transform 's|^|kde-ludora-1.7/|' \
			look-and-feel color-schemes icons && \
		rpmbuild -bs \
			--define "_sourcedir /tmp" \
			--define "_srcrpmdir $(outdir)" \
			--define "_builddir $(CURDIR)" \
			$(spec); \
	elif echo "$(spec)" | grep -q "fastfetch-settings"; then \
		cd $(CURDIR) && \
		tar czf /tmp/fastfetch-settings-1.0.tar.gz \
			--transform 's|^|fastfetch-settings-1.0/|' \
			ludora.txt config.jsonc && \
		rpmbuild -bs \
			--define "_sourcedir /tmp" \
			--define "_srcrpmdir $(outdir)" \
			--define "_builddir $(CURDIR)" \
			$(spec); \
	elif echo "$(spec)" | grep -q "plymouth-ludora"; then \
		cp $(CURDIR)/watermark.png /tmp/watermark.png && \
		rpmbuild -bs \
			--define "_sourcedir /tmp" \
			--define "_srcrpmdir $(outdir)" \
			--define "_builddir $(CURDIR)" \
			$(spec); \
	elif echo "$(spec)" | grep -q "calamares-config-ludora"; then \
		cd $(CURDIR) && \
		tar czf /tmp/calamares-config-ludora-1.8.tar.gz \
			--transform 's|^|calamares-config-ludora-1.8/|' \
			settings.conf modules branding scripts qml && \
		rpmbuild -bs \
			--define "_sourcedir /tmp" \
			--define "_srcrpmdir $(outdir)" \
			--define "_builddir $(CURDIR)" \
			$(spec); \
	elif echo "$(spec)" | grep -q "snapper-config-ludora"; then \
		cd $(CURDIR) && \
		tar czf /tmp/snapper-config-ludora-1.9.tar.gz \
			--transform 's|^|snapper-config-ludora-1.9/|' \
			ludora-snapper-setup.service \
			ludora-snapper-setup.sh \
			snapper-commit \
			ludora-snapshot-notify.sh \
			ludora-snapshot-notify.desktop \
			ludora-snapshot-commit.desktop && \
		rpmbuild -bs \
			--define "_sourcedir /tmp" \
			--define "_srcrpmdir $(outdir)" \
			--define "_builddir $(CURDIR)" \
			$(spec); \
		elif echo "$(spec)" | grep -q "desktop-defaults-ludora"; then \
		cd $(CURDIR) && \
		tar czf /tmp/desktop-defaults-ludora-1.1.tar.gz \
			--transform 's|^|desktop-defaults-ludora-1.1/|' \
			ludora-fastfetch.sh \
			ludora-apply-theme.sh \
			apply-ludora-theme-to-users.sh && \
		rpmbuild -bs \
			--define "_sourcedir /tmp" \
			--define "_srcrpmdir $(outdir)" \
			--define "_builddir $(CURDIR)" \
			$(spec); \
	elif echo "$(spec)" | grep -q "ludora-welcome"; then \
		_dir=$$(dirname $(spec)) && \
		tar czf /tmp/ludora-welcome-1.8.tar.gz \
			-C $$_dir \
			--transform 's|^|ludora-welcome-1.8/|' \
			ludora-welcome.py \
			ludora-welcome.desktop \
			ludora-welcome-app.desktop && \
		rpmbuild -bs \
			--define "_sourcedir /tmp" \
			--define "_srcrpmdir $(outdir)" \
			--define "_builddir $$_dir" \
			$(spec); \
	elif echo "$(spec)" | grep -q "snapper-packagekit"; then \
		_dir=$$(dirname $(spec)) && \
		tar czf /tmp/snapper-packagekit-1.0.tar.gz \
			-C $$_dir \
			--transform 's|^|snapper-packagekit-1.0/|' \
			snapper-packagekit \
			snapper-packagekit.service && \
		rpmbuild -bs \
			--define "_sourcedir /tmp" \
			--define "_srcrpmdir $(outdir)" \
			--define "_builddir $$_dir" \
			$(spec); \
	elif echo "$(spec)" | grep -q "ludora-rpmfusion-compat"; then \
		rpmbuild -bs \
			--define "_sourcedir $$(dirname $(spec))" \
			--define "_srcrpmdir $(outdir)" \
			$(spec); \
	elif echo "$(spec)" | grep -q "scx-flash"; then \
		_d=$$(dirname $(spec)) && \
		_v=$$(rpmspec -q --srpm --qf '%{version}\n' $(spec)) && \
		dnf -y install cargo xz && \
		curl -fsSL -o /tmp/scx-$$_v.tar.gz https://github.com/sched-ext/scx/archive/refs/tags/v$$_v.tar.gz && \
		rm -rf /tmp/scx-vendor && mkdir /tmp/scx-vendor && \
		tar xzf /tmp/scx-$$_v.tar.gz -C /tmp/scx-vendor && \
		cd /tmp/scx-vendor/scx-$$_v && \
		cargo vendor --locked vendor > /dev/null && \
		tar -cJf /tmp/scx-vendor-$$_v.tar.xz vendor && \
		cp $$_d/scx-flash.service $$_d/90-scx-flash.preset /tmp/ && \
		rpmbuild -bs \
			--define "_sourcedir /tmp" \
			--define "_srcrpmdir $(outdir)" \
			$(spec); \
	elif echo "$(spec)" | grep -q "gamescope-session-"; then \
		_u=$$(rpmspec -P $(spec) | awk '/^Source0:/{print $$2}') && \
		curl -fsSL -o /tmp/$$(basename $$_u) "$$_u" && \
		rpmbuild -bs \
			--define "_sourcedir /tmp" \
			--define "_srcrpmdir $(outdir)" \
			$(spec); \
	else \
		echo "No SRPM rule for $(spec) in .copr/Makefile" >&2; exit 1; \
	fi
