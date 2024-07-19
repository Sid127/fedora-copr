Name:           r2modman
Version:        3.1.49
Release:        1%{?dist}
Summary:        A simple and easy to use mod manager for several games using Thunderstore.

License:        MIT
URL:            https://github.com/ebkr/r2modmanPlus
Source0:        https://github.com/ebkr/r2modmanPlus/archive/refs/tags/v%{version}.tar.gz
Source1:        r2modman.desktop

BuildRequires:  nodejs14
BuildRequires:  yarn
BuildRequires:  python2
BuildRequires:  nvm

Requires:       electron11
Requires:       nodejs14

%description
A simple and easy to use mod manager for several games using Thunderstore.

%prep
%setup -q -n r2modmanPlus-%{version}

%build
source /usr/share/nvm/init-nvm.sh
nvm install 14
yarn install
yarn build-linux

%check
source /usr/share/nvm/init-nvm.sh
node test/folder-structure-testing/populator.mjs
yarn test:unit

%install
mkdir -p %{buildroot}/usr/share/r2modman
install -m 644 dist/electron/Packaged/linux-unpacked/resources/app.asar %{buildroot}/usr/share/r2modman/app.asar

mkdir -p %{buildroot}/usr/bin
cat > %{buildroot}/usr/bin/r2modman << EOF
#!/bin/bash
exec electron11 /usr/share/r2modman/app.asar "\$@"
EOF
chmod 755 %{buildroot}/usr/bin/r2modman

mkdir -p %{buildroot}/usr/share/applications
install -m 644 %{SOURCE1} %{buildroot}/usr/share/applications/r2modman.desktop

mkdir -p %{buildroot}/usr/share/icons/hicolor/48x48/apps
for icon in src/assets/icon/*; do
    install -m 644 "$icon" %{buildroot}/usr/share/icons/hicolor/48x48/apps/r2modman.png
done

mkdir -p %{buildroot}/usr/share/licenses/r2modman
install -m 644 LICENSE %{buildroot}/usr/share/licenses/r2modman/LICENSE

%files
/usr/bin/r2modman
/usr/share/r2modman/app.asar
/usr/share/applications/r2modman.desktop
/usr/share/icons/hicolor/48x48/apps/r2modman.png
/usr/share/licenses/r2modman/LICENSE

%changelog
%autochangelog
