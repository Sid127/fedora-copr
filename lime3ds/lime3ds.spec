%global toolchain gcc

Name:           lime3ds
Version:        2116
Release:        1%{?dist}
Summary:        A Nintendo 3DS emulator based on Citra

License:        GPLv2
URL:            https://github.com/Lime3DS/Lime3DS
Source0:        https://github.com/Lime3DS/Lime3DS/releases/download/%{version}/lime3ds-unified-source-%{version}.tar.xz

BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  SDL2-devel
BuildRequires:  openssl-devel
BuildRequires:  qt6-qtbase-devel
BuildRequires:  qt6-qtmultimedia-devel
BuildRequires:  portaudio-devel
BuildRequires:  libX11-devel
BuildRequires:  libXext-devel
BuildRequires:  jack-audio-connection-kit-devel
BuildRequires:  pipewire-devel
BuildRequires:  esound-devel

Requires:       SDL2
Requires:       qt6-qtbase
Requires:       qt6-qtmultimedia
Requires:       portaudio
Requires:       libX11
Requires:       libXext
Requires:       jack-audio-connection-kit
Requires:       pipewire
Requires:       esound

%description
A Nintendo 3DS emulator based on Citra

%prep
%autosetup -n lime3ds-unified-source-%{version} -p1

%build
%cmake
%cmake_build

%install
%make_install INSTALL_ROOT=%{buildroot}

%files
%{_bindir}/lime3ds
%{_bindir}/lime3ds-qt
%{_bindir}/lime3ds-room
%{_datadir}/icons/hicolor/scalable/apps/lime3ds.svg
%{_datadir}/application/lime3ds-qt.desktop
%{_datadir}/man/man6/lime3ds-qt.6.gz
%{_datadir}/man/man6/lime3ds.gz
%{_datadir}/mime/packages/lime3ds.xml
%license license.txt

%changelog
%autochangelog
