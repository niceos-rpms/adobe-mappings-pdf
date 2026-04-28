Name:               adobe-mappings-pdf
Version:            20230118
Release:            1%{?dist}
Summary:            Adobe dataset for character encoding mappings used in PDF documents
Summary(ru):        Набор данных от Adobe для сопоставления кодировок, используемых в PDF-документах

License:            BSD-3-Clause
URL:                https://www.adobe.com/
Source0:            https://github.com/adobe-type-tools/mapping-resources-pdf/archive/%{version}.tar.gz#/mapping-resources-pdf-%{version}.tar.gz

Packager:           NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:             NiceSOFT
Distribution:       NiceOS.Core
BugURL:             https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:          noarch

BuildRequires:      git
BuildRequires:      make

%description
Adobe PDF mapping resources provide character encoding mapping tables used by
software that processes PDF documents. These resources are used for tasks such
as converting CID (Character ID) values to character codes and mapping one
character encoding to another.

These resources should not be confused with Adobe CMap files, as they serve
different purposes. They are commonly used by software such as Ghostscript to
handle text correctly in PDF documents.

%description -l ru
Adobe Mappings PDF — набор ресурсов сопоставления кодировок, используемых
программами для обработки PDF-документов. Ресурсы применяются для различных
задач, например: преобразование CID (Character ID) в код символа и преобразование
одного кодового представления символов в другое.

Эти ресурсы не следует путать с CMap-файлами Adobe, так как они выполняют другие
функции. Обычно используются в таких приложениях, как Ghostscript, для
корректной обработки текста в PDF.

%package devel
Summary:            Developer files for the adobe-mappings-pdf package
Summary(ru):        Файлы разработчика для пакета adobe-mappings-pdf
Requires:           %{name} = %{version}-%{release}

%description -n %{name}-devel
This subpackage contains development-related resources for adobe-mappings-pdf.

%description -l ru -n %{name}-devel
Подпакет содержит ресурсы, необходимые для разработки, связанной с
adobe-mappings-pdf.

%prep
%autosetup -n mapping-resources-pdf-%{version} -S git

%build
# RU: В этом пакете компиляция не требуется.
# EN: No compilation is required for this package.

%install
%make_install prefix=%{_prefix}

install -m 0755 -d %{buildroot}%{_datadir}/adobe/resources/mapping

for dir in pdf2other pdf2unicode; do
    install -m 0755 -d %{buildroot}%{_datadir}/adobe/resources/mapping/$dir
    if [ -d mapping/$dir ]; then
        install -m 0644 -p mapping/$dir/* %{buildroot}%{_datadir}/adobe/resources/mapping/$dir/ || true
    fi
done

# Generate the macro containing the root path to our mappings files:
install -m 0755 -d %{buildroot}%{_rpmconfigdir}/macros.d
 
cat > %{buildroot}%{_rpmconfigdir}/macros.d/macros.%{name} << _EOF
%%adobe_mappings_rootpath     %{_datadir}/adobe/resources/mapping/
_EOF

%files
%doc README.md
%license LICENSE.txt
 
%dir %{_datadir}/adobe
%dir %{_datadir}/adobe/resources
%dir %{_datadir}/adobe/resources/mapping
 
%{_datadir}/adobe/resources/mapping/pdf2other
%{_datadir}/adobe/resources/mapping/pdf2unicode
 
%files devel
%{_rpmconfigdir}/macros.d/macros.%{name}

%changelog
* Tue Apr 28 2026 NiceOS Team <support@niceos.ru> - 20230118-1
- EN: - Updated adobe-mappings-pdf to version 20230118 with updated Adobe-CNS1-UCS2, Adobe-GB1-UCS2, Adobe-Japan1-UCS2, and Adobe-KR-UCS2 mapping files
- RU: - Обновлен пакет adobe-mappings-pdf до версии 20230118 с обновленными файлами сопоставления кодировок Adobe


* Wed Jan 21 2026 NiceOS Team <niceos@ncsgp.ru> - 20190401-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
