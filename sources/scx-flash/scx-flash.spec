# sha256 of the reviewed v%{version} tag tarball (Source0)
%global scx_sha256 9672727d186629cb5b291a1c48a5f2f16fae9ae127031cc0e7d7658a2b56434a

Name:           scx-flash
Version:        1.1.5
Release:        2%{?dist}
Summary:        sched_ext scheduler scx_flash, run with -m all
# scx itself; vendored crates carry their own licenses (see vendor/)
License:        GPL-2.0-only
URL:            https://github.com/sched-ext/scx
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/scx-%{version}.tar.gz
# All crates from the tag's Cargo.lock, made by .copr/Makefile with
# `cargo vendor --locked` (cargo checks every crate against the lock hashes):
#   tar -cJf scx-vendor-%%{version}.tar.xz vendor
Source1:        scx-vendor-%{version}.tar.xz
Source2:        scx-flash.service
Source3:        90-scx-flash.preset

ExclusiveArch:  x86_64

BuildRequires:  rpm_macro(cargo_build)
BuildRequires:  clang
BuildRequires:  llvm
BuildRequires:  elfutils-libelf-devel
BuildRequires:  zlib-devel
BuildRequires:  make
BuildRequires:  pkgconfig
BuildRequires:  systemd-rpm-macros

# Same /usr/bin/scx_flash as the CachyOS COPR package
Conflicts:      scx-scheds

%description
scx_flash from the sched-ext/scx project: a sched_ext (BPF) scheduler that
replaces the kernel's fair scheduler for normal tasks while it runs. This
package ships only scx_flash and scx-flash.service, which runs it with
"-m all" (all CPUs in the primary scheduling domain), only on non-Ludora
kernels (the Fedora kernel used for EAC games). The service is enabled
by default; on Ludora kernels and inside containers its conditions make it
a no-op.

%prep
echo "%{scx_sha256}  %{SOURCE0}" | sha256sum -c -
%autosetup -n scx-%{version} -a 1
%cargo_prep -v vendor

%build
cd scheds/rust/scx_flash
%cargo_build

%install
install -Dm755 target/rpm/scx_flash -t %{buildroot}%{_bindir}
install -Dm644 %{SOURCE2} -t %{buildroot}%{_unitdir}
install -Dm644 %{SOURCE3} -t %{buildroot}%{_presetdir}

%post
%systemd_post scx-flash.service

%preun
%systemd_preun scx-flash.service

%postun
%systemd_postun_with_restart scx-flash.service

%files
%license LICENSE
%doc scheds/rust/scx_flash/README.md
%{_bindir}/scx_flash
%{_unitdir}/scx-flash.service
%{_presetdir}/90-scx-flash.preset

%changelog
* Thu Dec 24 2026 Lars Soe Mikkelsen <larssoemikkelsen@gmail.com> - 1.1.5-2
- scx-flash.service: skip containers (ConditionVirtualization=!container);
  a container shares the host kernel and may not change its scheduler, the
  unit failed with "Permission denied" at every start

* Mon Dec 07 2026 Lars Soe Mikkelsen <larssoemikkelsen@gmail.com> - 1.1.5-1
- Initial package: scx_flash only, with a service for "-m all" on
  non-Ludora kernels, enabled by default
