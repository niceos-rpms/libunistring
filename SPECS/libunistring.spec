%bcond_with 32bit

Name:           libunistring
Version:        1.3
Release:        1%{?dist}
Summary:        Library for working with Unicode strings
Summary(ru):    Библиотека для работы с Unicode-строками
License:        LGPL-3.0-or-later
URL:            https://www.gnu.org/software/libunistring
Source0:        https://ftp.gnu.org/gnu/libunistring/%{name}-%{version}.tar.xz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

Provides:       bundled(gnulib)

%description
libunistring provides functions for manipulating Unicode strings. It includes
routines for normalization, transformation, comparison, and other common
operations needed for internationalized text processing.

%description -l ru
libunistring предоставляет функции для работы со строками Unicode. Она позволяет
выполнять операции с текстом на различных языках, включая нормализацию,
преобразование и сравнение строк. Библиотека полезна для приложений, которым
нужна международная поддержка текста.

%package        devel
Summary:        Development files for the libunistring library
Summary(ru):    Файлы разработки для библиотеки libunistring
Requires:       %{name} = %{version}-%{release}

%description    devel
This subpackage contains headers and development files required to build
applications against libunistring.

%description -l ru devel
Этот подпакет содержит файлы для разработки, включая заголовочные файлы и
библиотеки, необходимые для создания приложений, использующих libunistring.

%if %{with 32bit}
%package_32bit
%endif

%prep
%setup -q -n %{name}-%{version}

%build
mkdir -pv build64
pushd build64
%configure64 \
    --disable-static \
    --docdir=/usr/share/doc/libunistring-1.3
%make_build
popd

%if %{with 32bit}
mkdir -pv build32
pushd build32
%configure32 --disable-static
%make_build
popd
%endif

%install
%make64_install
%if %{with 32bit}
%make32_install
%endif

%check
%make_build check

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%defattr(-,root,root)
%{_libdir}/*.so.*

%files devel
%defattr(-,root,root)
%{_docdir}/*
%{_includedir}/*.h
%{_includedir}/unistring/*.h
%{_libdir}/*.so
/usr/share/info/libunistring.info.gz

%if %{with 32bit}
%files_32bit
# RU: 32-bit подпакет формируется макросами NiceOS; список файлов оставлен как в исходном spec.
# EN: The 32-bit subpackage contents are handled by NiceOS macros; the file list is kept as in the original spec.
%endif

%changelog
* Wed Jan 07 2026 NiceOS Team <niceos@ncsgp.ru> - 1.3-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
