# Fedora packaging for the Moka icon theme, which Fedora retired but Regolith's looks use.
# Debian's moka-icon-theme 5.5.0 is upstream's master (2019-05-30, after the last tag v5.4.0); Moka inherits Faba.
%global debug_package %{nil}

Name:           moka-icon-theme
Version:        5.5.0
Release:        1%{?dist}
Summary:        Moka icon theme
License:        CC-BY-SA-4.0 AND GPL-3.0-only
URL:            https://github.com/snwh/moka-icon-theme
Source0:        %{name}-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  meson
Requires:       faba-icon-theme

%description
Moka is a stylized Linux desktop icon set by Sam Hewitt, packaged here for the
Regolith looks that use it (as Debian and Ubuntu ship it).

%prep
%autosetup

%build
%meson
%meson_build

%install
%meson_install

%files
%license LICENSE_CC-BY-SA LICENSE_GPL
%doc README.md AUTHORS
%{_datadir}/icons/Moka/

%changelog
* Fri Dec 04 2026 Joseph Moon <joemoonmeta@meta.com> - 5.5.0-1
- Initial Fedora packaging for Regolith (the Debian package's version and dependencies)
