Name:           perl-XML-SAX-Base
Version:        1.09
Release:        1%{?dist}
Summary:        Base class SAX drivers and filters
Summary(ru):    Базовый класс SAX-драйверов и фильтров
License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/release/XML-SAX-Base
Source0:        https://cpan.metacpan.org/authors/id/G/GR/GRANTM/XML-SAX-Base-%{version}.tar.gz
BuildArch:      noarch

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

Conflicts:      perl-XML-SAX < 0.99-1

BuildRequires:  make
BuildRequires:  perl
BuildRequires:  perl(Config)
BuildRequires:  perl(ExtUtils::MakeMaker) >= 6.76

# RU: Для выполнения модуля.
# EN: Required to run the module.
BuildRequires:  perl(Carp)

# RU: Для прогонки тестов (и для подпакета tests).
# EN: Needed to run tests (and for the tests subpackage).
BuildRequires:  perl(Test::More)

# RU: Фильтрация автозависимостей для подпакета tests.
# RU: В тестах встречаются относительные require './t/*.pl', из-за чего генератор может
# RU: добавить Requires вида perl(.::t/...), которых не существует — это ломает установку -tests.
# EN: Auto-dependency filtering for the tests subpackage.
# EN: Some tests use relative requires like './t/*.pl', which may lead the generator to add
# EN: bogus Requires such as perl(.::t/...) that do not exist, breaking -tests installation.
%global __requires_exclude %{?__requires_exclude:%{__requires_exclude}|}^perl\\(\\.::t/.*\\)$
%global __requires_exclude_from %{?__requires_exclude_from:%{__requires_exclude_from}|}^%{_libexecdir}/%{name}/t/
%global __provides_exclude_from %{?__provides_exclude_from:%{__provides_exclude_from}|}^%{_libexecdir}/%{name}/t/

%description
This module has a very simple task: it is a base class for Perl SAX drivers and
filters. Its default behavior is to pass the input directly to the output
unchanged. It is useful as a base class so you don't have to implement common
callbacks such as characters().

%description -l ru
Задача модуля проста: он служит базовым классом для SAX-драйверов и фильтров
Perl. По умолчанию он передаёт входные события на выход без изменений. Полезен
как базовый класс, чтобы не реализовывать типовые callback’и вроде characters().

%package        tests
Summary:        Tests for %{name}
Summary(ru):    Тесты для %{name}
BuildArch:      noarch
Requires:       %{name} = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       perl-Test-Harness

%description -n %{name}-tests
Tests from %{name}. Execute them with "%{_libexecdir}/%{name}/test".

%description -l ru -n %{name}-tests
Набор тестов из %{name}. Запуск: "%{_libexecdir}/%{name}/test".

%prep
%autosetup -n XML-SAX-Base-%{version}

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1

%make_build

%install
%make_install
%perl_process_packlist
%perl_gen_filelist

# RU: На всякий случай удаляем пустые .bs, если они появились.
# EN: Just in case, remove empty .bs files if they were generated.
find %{buildroot} -type f -name '*.bs' -size 0 -delete

%{_fixperms} -c %{buildroot}

# RU: Установка тестов в отдельный подпакет tests.
# EN: Install tests into a separate tests subpackage.
mkdir -p %{buildroot}%{_libexecdir}/%{name}
cp -a t %{buildroot}%{_libexecdir}/%{name}/

# RU: Снимаем executable-биты с тестов, чтобы не плодить ложные perl(...) Requires
# RU: (prove не требует executable-бита у .t/.pl).
# EN: Drop executable bits to avoid spurious perl(...) Requires
# EN: (prove does not require .t/.pl to be executable).
find %{buildroot}%{_libexecdir}/%{name}/t -type f -exec chmod -x {} + || :

cat > %{buildroot}%{_libexecdir}/%{name}/test << 'EOF'
#!/bin/sh
set -e
cd "$(dirname "$0")"
NPROC="$(getconf _NPROCESSORS_ONLN 2>/dev/null || echo 1)"
# RU: Явно добавляем t и t/lib в @INC и запускаем дерево t.
# EN: Explicitly add t and t/lib to @INC and run the t tree.
exec prove -I . -I t -I t/lib -j "${NPROC}" t
EOF
chmod +x %{buildroot}%{_libexecdir}/%{name}/test

%check
%{__make} test

%files -f %{name}.files
%doc Changes README

%files -n %{name}-tests
%{_libexecdir}/%{name}

%changelog
* Mon Jan 19 2026 NiceOS Team <niceos@ncsgp.ru> - 1.09-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
