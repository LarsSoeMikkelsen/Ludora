%global appname MangoHud
%global _lto_cflags %{nil}
# Bundled subprojects, versions and file names as pinned in v0.8.4's
# subprojects/*.wrap. The archives go into subprojects/packagecache, where
# meson checks each source_hash and applies MangoHud's own packagefiles.
%global imgui_ver 1.91.6
%global implot_ver 0.16
%global implot_wrapdb 0.16-1
%global vulkan_headers_ver 1.4.346

Name:           mangohud
Version:        0.8.4
Release:        3%{?dist}
Summary:        Vulkan and OpenGL overlay for monitoring FPS, temperatures, CPU/GPU load

License:        MIT
URL:            https://github.com/flightlessmango/MangoHud
Source0:        %{url}/archive/v%{version}/%{appname}-%{version}.tar.gz
# imgui
Source1:        https://github.com/ocornut/imgui/archive/refs/tags/v%{imgui_ver}.tar.gz#/imgui-%{imgui_ver}.tar.gz
# implot (source + wrapdb build files)
Source2:        https://github.com/epezent/implot/archive/refs/tags/v%{implot_ver}.zip#/implot-%{implot_ver}.zip
Source3:        https://wrapdb.mesonbuild.com/v2/implot_%{implot_wrapdb}/get_patch#/implot_%{implot_wrapdb}_patch.zip
# Vulkan-Headers and Vulkan-Utility-Libraries
Source4:        https://github.com/KhronosGroup/Vulkan-Headers/archive/v%{vulkan_headers_ver}.tar.gz#/vulkan-headers-%{vulkan_headers_ver}.tar.gz
Source5:        https://github.com/KhronosGroup/Vulkan-Utility-Libraries/archive/v%{vulkan_headers_ver}.tar.gz#/vulkan-utility-libraries-%{vulkan_headers_ver}.tar.gz
Source20:       README.Fedora.md

BuildRequires:  vulkan-headers
BuildRequires:  appstream
BuildRequires:  dbus-devel
BuildRequires:  gcc-c++
BuildRequires:  git-core
BuildRequires:  glew-devel
BuildRequires:  glfw-devel
BuildRequires:  glslang-devel
BuildRequires:  libappstream-glib
BuildRequires:  libstdc++-static
BuildRequires:  mesa-libGL-devel
BuildRequires:  meson >= 0.60
BuildRequires:  python3-mako
BuildRequires:  spdlog-devel
BuildRequires:  pkgconfig(dbus-1)
BuildRequires:  pkgconfig(dri)
BuildRequires:  pkgconfig(gl)
BuildRequires:  pkgconfig(glew)
BuildRequires:  pkgconfig(glfw3)
BuildRequires:  pkgconfig(libdrm)
BuildRequires:  pkgconfig(xkbcommon)
BuildRequires:  pkgconfig(nlohmann_json)
# Tip and memo if upstream decide to unbundle vulkan-headers
# BuildRequires:  pkgconfig(vulkan) < 1.3.241
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(x11)

Requires:       python3-matplotlib
Requires:       python3-numpy
Requires:       hicolor-icon-theme
Requires:       vulkan-loader%{?_isa}

Recommends:     (mangohud(x86-32) if glibc(x86-32))

Suggests:       %{name}-mangoplot
Suggests:       goverlay

Provides:       bundled(imgui) = %{imgui_ver}
Provides:       bundled(implot) = %{implot_ver}
Provides:       bundled(vulkan-headers) = %{vulkan_headers_ver}
Provides:       bundled(vulkan-utility-libraries) = %{vulkan_headers_ver}

%global _description %{expand:
A Vulkan and OpenGL overlay for monitoring FPS, temperatures, CPU/GPU load and
more.}

%description %{_description}


%package        mangoplot
Summary:        Local visualization "mangoplot" for %{name}
BuildArch:      noarch

Requires:       %{name} = %{version}-%{release}
Requires:       python3-matplotlib
Requires:       python3-numpy

%description    mangoplot
Local visualization "mangoplot" for %{name}.


%prep
%autosetup -n %{appname}-%{version} -p1
mkdir -p subprojects/packagecache
cp -p %{SOURCE1} %{SOURCE2} %{SOURCE3} %{SOURCE4} %{SOURCE5} subprojects/packagecache/

%build
%meson \
    -Dmangoapp=true \
    -Dmangohudctl=true \
    -Dinclude_doc=true \
    -Duse_system_spdlog=enabled \
    -Dwith_wayland=enabled \
    -Dwith_xnvctrl=disabled \
    -Dtests=disabled \
    %{nil}
%meson_build


%install
%meson_install

# ERROR: ambiguous python shebang
sed -i "s@#!/usr/bin/env python@#!/usr/bin/python3@" \
    %{buildroot}%{_bindir}/mangoplot

# Remove bundled static libraries that we don't want to package
rm -f %{buildroot}%{_libdir}/libimgui.a
rm -f %{buildroot}%{_libdir}/libimplot.a

# Install Fedora docs
install -D -p -m 0644 %{SOURCE20} %{buildroot}%{_docdir}/%{name}/README.Fedora.md

%check
# https://github.com/flightlessmango/MangoHud/issues/812
# ? tag-invalid           : stock icon is not valid [io.github.flightlessmango.mangohud]
%dnl appstream-util validate-relax --nonet %{buildroot}%{_metainfodir}/*.xml

%files
%license LICENSE
%doc README.md presets.conf.example README.Fedora.md
%{_bindir}/%{name}*
%{_bindir}/mangoapp
%{_datadir}/icons/hicolor/scalable/*/*.svg
%{_datadir}/vulkan/implicit_layer.d/*Mango*.json
%{_docdir}/%{name}/%{appname}.conf.example
%{_libdir}/%{name}/
%{_mandir}/man1/%{name}.1*
%{_mandir}/man1/mangoapp.1*
%{_metainfodir}/*.metainfo.xml

%files mangoplot
%{_bindir}/mangoplot
