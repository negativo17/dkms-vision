%global commit 845d6f8bdf66ff1f455901da9de5e00a53a83dce
%global shortcommit %{sub %{commit} 1 7}
%global date 20260507

%global debug_package %{nil}
%global dkms_name vision

Name:       dkms-%{dkms_name}
Version:    0^%{date}git%{shortcommit}
Release:    2%{?dist}
Summary:    Kernel driver for the Intel Computer Vision System (ICVS)
License:    GPL-2.0-only
URL:        https://github.com/intel/vision-drivers
BuildArch:  noarch

Source0:    %{url}/archive/%{commit}.tar.gz#/vision-drivers-%{shortcommit}.tar.gz

Provides:   %{dkms_name}-kmod = %{version}
Requires:   dkms
Requires(post): dkms
Requires(preun): dkms

%description
Kernel driver (intel_cvs) for the Intel Computer Vision System (ICVS). It is
used together with the Intel IPU cameras on recent Intel platforms.

%prep
%autosetup -p1 -n vision-drivers-%{commit}

sed -i \
    -e 's/PACKAGE_NAME=.*/PACKAGE_NAME=%{dkms_name}/g' \
    -e 's/PACKAGE_VERSION=.*/PACKAGE_VERSION=%{version}/g' \
    dkms.conf

%build

%install
# Create empty tree:
mkdir -p %{buildroot}%{_usrsrc}/%{dkms_name}-%{version}/
cp -fr * %{buildroot}%{_usrsrc}/%{dkms_name}-%{version}/

%post
dkms add -m %{dkms_name} -v %{version} -q || :
# Rebuild and make available for the currently running kernel:
dkms build -m %{dkms_name} -v %{version} -q || :
dkms install -m %{dkms_name} -v %{version} -q --force || :

%preun
# Remove all versions from DKMS registry:
dkms remove -m %{dkms_name} -v %{version} -q --all || :

%files
%{_usrsrc}/%{dkms_name}-%{version}

%changelog
* Mon Nov 30 2026 Simone Caronni <negativo17@gmail.com> - 0^20260507git845d6f8-2
- Require dkms for the scriptlets.

* Wed Jul 08 2026 Simone Caronni <negativo17@gmail.com> - 0^20260507git845d6f8-1
- First build.
