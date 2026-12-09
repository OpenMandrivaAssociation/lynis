Summary:	Security and system auditing tool
Name:		lynis
Version:	3.1.7
Release:	1
License:	GPLv3
Group:		System/Configuration/Other
# https://snapshot.debian.org/file/e971a1065bdd431aee759375d1c534ece67df7e1
Source0:	lynis-%{version}.tar.gz
URL:		https://cisofy.com/lynis/
BuildArch:	noarch

%description
Lynis is a security and system auditing tool. It scans a system for
security settings, logging, installed software, and common hardening
gaps.

3.1.6 added OpenMandriva detection. 3.1.7 updates the end-of-life
database and OS detection.

%prep
%setup -q -n lynis

%install
install -d %{buildroot}%{_sysconfdir}/lynis
install -m 644 default.prf %{buildroot}%{_sysconfdir}/lynis/default.prf
install -d %{buildroot}%{_bindir}
install -m 755 lynis %{buildroot}%{_bindir}/lynis
install -d %{buildroot}%{_mandir}/man8
install -m 644 lynis.8 %{buildroot}%{_mandir}/man8/lynis.8
install -d %{buildroot}/usr/share/lynis/include
install -d %{buildroot}/usr/share/lynis/plugins
install -d %{buildroot}/usr/share/lynis/db
cp -a include/. %{buildroot}/usr/share/lynis/include/
cp -a plugins/. %{buildroot}/usr/share/lynis/plugins/
cp -a db/. %{buildroot}/usr/share/lynis/db/

%files
%{_bindir}/lynis
%doc CHANGELOG.md FAQ LICENSE README
%{_mandir}/man8/lynis.8*
%dir %{_sysconfdir}/lynis
%config(noreplace) %{_sysconfdir}/lynis/default.prf
/usr/share/lynis

%changelog
* Mon Oct 04 2010 Zombie Ryushu <ryushu@mandriva.org> 1.2.9-1mdv2011.0
+ Revision: 582920
- Fix group
- Fix group
- import lynis



* Wed Oct 08 2008 -n mrdocs at opensuse.org
- change the files listing to pacify rpmlint
* Tue Aug 26 2008 -n mrdocs at opensuse.org
- 1.2.1 release
* Tue Aug 26 2008 -n mrdocs at opensuse.org
- 1.2.0 release
* Sun Aug 10 2008 -n mrdocs at opensuse.org
- New test: AppArmor framework check [MACF-6204]
- New test: FreeBSD boot loader test [BOOT-5124]
- New test: PHP option register_globals [PHP-2368]
- New test: Promiscuous network interfaces (Linux) [NETW-3015]
- Report option 'bootloader' added to several tests
- Added readlink binary check
- Extended file check (IsWorldWritable) for symlinks
- Added /usr/local/etc to sudoers test [AUTH-9250]
- Improved FreeBSD banner output [BANN-7113]
- Removed incorrect line at promiscuous interface test [NETW-3014]
- Fix: Show only once the GRUB test output [BOOT-5121]
- Fix: Typo in NTP test [TIME-3104]
- Fix: Skip NTP test in /etc/cron.d if empty [TIME-3104]
- Fix: Initialize values when performing an update check without connection
- Fix: Solaris id function has been fixed
- Disabled FreeBSD double packages tests, due minor issues [PKGS-7303]
- Changed LDAP/MySQL running states [LDAP-2219] [DBS-1804]
- Replaced ifconfig calls with IFCONFIGBINARY
- Renamed tests_auditing to tests_mac_frameworks
- Several tests improved with extended logging

* Thu Jul 17 2008 -n mrdocs at opensuse.org
- several improved tests for networking, php, LDAP, NTP, and MySQL
- extended support for Mac OS X and Solaris
- updated documentation on the Web site, profile, and FAQ. 
* Sun Jun 29 2008 -n mrdocs at opensuse.org
- It also fixes several incorrect messages, has improved logging, SuSE Linux detection
- and a better way of collecting the warning messages
* Fri Jun 20 2008 -n mrdocs at opensuse.org
- This release adds a big amount of new tests including syslog
- Solaris zones, LDAP authentication, iptables, sudoers files
- and home directories. 
- improved warning/error messages, improved logging, ID reassignments
- few small bugfixes. 

* Wed Jun 11 2008 -n mrdocs at opensuse.org
- new version 
* Sun Jun 01 2008 -n mrdocs at opensuse.org
- first build server package

