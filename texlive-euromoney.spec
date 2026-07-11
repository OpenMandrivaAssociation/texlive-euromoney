%global tl_name euromoney
%global tl_revision 73069

Name:		texlive-%{tl_name}
Epoch:		1
Version:	0.1.1
Release:	%{tl_revision}.1
Summary:	Vectorial coins and banknotes in euro, with stacking option
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/euromoney
License:	lppl1.3c pd
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/euromoney.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/euromoney.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
With this package you can insert vectorial coins and banknotes in euro,
with stacking option. Three designs are available: full color, simple
color, and simple B&W. The PDF files were obtained by converting svg
files found at openclipart (CC0 1.0 UNIVERSAL), by user frankes.

