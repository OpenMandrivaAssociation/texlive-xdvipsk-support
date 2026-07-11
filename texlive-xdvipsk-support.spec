%global tl_name xdvipsk-support
%global tl_revision 78653

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.1
Release:	%{tl_revision}.1
Summary:	LuaLaTeX packages for the xdvipsk binary (dvips extension)
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/luatex/latex/xdvipsk-support
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/xdvipsk-support.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/xdvipsk-support.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Requires:	texlive(xdvipsk)
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This LaTeX package bundle offers support for xdvipsk, an extension of
the dvips binary. xdvipsk supports BMP, PCX, TIFF, JPEG, and PNG formats
and performs scaling, rotating, trim, and viewport operations like EPS
images. The xdvispk.def driver for the graphics package offers a LaTeX
interface. However, it lacks clipping, trimming, and viewport
operations. The LuaLaTeX package xdvipskmaps provides OpenType font
support for xdvipsk. It generates map files containing information about
OpenType fonts used in DVI files.

