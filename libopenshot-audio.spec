Summary:	Audio library used by OpenShot
Name:		libopenshot-audio
Version:	1.0.1
Release:	1
License:	GPL v3+
Group:		Libraries
Source0:	https://github.com/OpenShot/libopenshot-audio/archive/v%{version}/%{name}-%{version}.tar.gz
# Source0-md5:	183d34a996cd161d2abdb557754aa7cc
URL:		http://openshot.org/
BuildRequires:	alsa-lib-devel
BuildRequires:	cmake
BuildRequires:	freetype-devel
BuildRequires:	xorg-lib-libX11-devel
BuildRequires:	xorg-lib-libXcursor-devel
BuildRequires:	xorg-lib-libXinerama-devel
BuildRequires:	xorg-lib-libXrandr-devel

%description
OpenShot Audio Library (libopenshot-audio) is an open-source project
powered by JUCE, and enables high-quality audio editing and playback
for libopenshot.

%package devel
Summary:	Development files for %{name}
Requires:	%{name} = %{version}-%{release}

%description devel
The %{name}-devel package contains libraries and header files for
developing applications that use %{name}.

%prep
%setup -q

%build
install -d build

cd build
%cmake ..
%{__make}

%install
rm -rf $RPM_BUILD_ROOT

%{__make} -C build install \
	DESTDIR=$RPM_BUILD_ROOT

# Looks like some Java junk
%{__rm} -rf $RPM_BUILD_ROOT%{_docdir}/API

%clean
rm -rf $RPM_BUILD_ROOT

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%defattr(644,root,root,755)
%doc AUTHORS README.md
%{_libdir}/libopenshot-audio.so.*.*
%ghost %{_libdir}/libopenshot-audio.so.10

%files devel
%defattr(644,root,root,755)
%{_libdir}/cmake/OpenShotAudio
%{_includedir}/%{name}
%{_libdir}/libopenshot-audio.so
%attr(755,root,root) %{_bindir}/openshot-audio-demo
%{_mandir}/man1/openshot-audio-demo.1*
