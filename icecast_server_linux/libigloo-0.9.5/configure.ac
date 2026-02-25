m4_define(libigloo_major, 0)
m4_define(libigloo_minor, 9)
m4_define(libigloo_patch, 5)
m4_define(libigloo_version, libigloo_major.libigloo_minor.libigloo_patch)

AC_INIT([libigloo], libigloo_version, [icecast@xiph.org])

AC_PREREQ([2.67])

AC_CONFIG_AUX_DIR([build-aux])
AC_CONFIG_MACRO_DIR([m4])

AM_INIT_AUTOMAKE([1.14 tar-ustar foreign dist-zip subdir-objects -Wall -Werror])

AC_DEFINE([igloo_VERSION_MAJOR], libigloo_major, [igloo library major version])
AC_DEFINE([igloo_VERSION_MINOR], libigloo_minor, [igloo library minor version])
AC_DEFINE([igloo_VERSION_PATCH], libigloo_patch, [igloo library patch version])
AC_DEFINE([igloo_VERSION_STRING], "libigloo/libigloo_version", [igloo library version string])

AC_PROG_CC
AM_PROG_AR

PKG_INSTALLDIR

AX_APPEND_COMPILE_FLAGS([-Wall -Wextra])

dnl With clang, we want an error for unknown flags instead of just warn
AX_APPEND_COMPILE_FLAGS([-Werror=unknown-warning-option -Werror=invalid-command-line-argument])

AC_SYS_LARGEFILE
AC_DEFINE([_GNU_SOURCE], 1, [Define to include GNU extensions to POSIX])

dnl Set build/host to default values
AC_CANONICAL_HOST
AC_CANONICAL_BUILD


LT_INIT


dnl Sanitizer flags

AC_ARG_WITH([sanitizer],
    [AS_HELP_STRING([--with-sanitizer=(address/memory/undefined/thread)],
        [build with sanitizer flags (default disabled)])],
     [],
     [with_sanitizer=no])

AS_VAR_IF(with_sanitizer, no, [], [
    AX_CHECK_COMPILE_FLAG([-fsanitize=${with_sanitizer}], [
        AX_APPEND_FLAG([-fsanitize=${with_sanitizer}])
        AX_APPEND_FLAG([-fsanitize=${with_sanitizer}], [LDFLAGS])
    ], [
        AC_MSG_ERROR(["-fsanitize=${with_sanitizer} not supported!"])
    ])
    AX_APPEND_FLAG([-g])

    AS_CASE("${with_sanitizer}",
      [address], [
        AX_APPEND_COMPILE_FLAGS([-fsanitize-address-use-after-scope -fno-omit-frame-pointer -fsanitize=pointer-compare -fsanitize=pointer-subtract])
      ],
      []
    )
])

dnl Check for attributes
AX_GCC_TYPE_ATTRIBUTE([transparent_union])

dnl Checks for header files.
AC_HEADER_ASSERT
AC_HEADER_STDC
AC_HEADER_TIME

AC_CHECK_HEADERS([stdint.h stdbool.h stdarg.h inttypes.h], [
  ice_found_std_headers="yes";
  break;
])

AS_IF([test "$ice_found_std_headers" != "yes"], [
  AC_MSG_ERROR([Unable to find the standard headers])
])

AC_CHECK_HEADERS([sys/select.h errno.h fcntl.h sys/random.h])

AC_CHECK_FUNCS([open close read write fopen fclose fread fwrite], [], [AC_MSG_ERROR([Required I/O functions missing])])

AC_CHECK_FUNCS_ONCE([clock_gettime gettimeofday ftime clock_nanosleep nanosleep usleep select])

AC_CHECK_FUNCS_ONCE([sysconf])

AC_CHECK_FUNCS_ONCE([uname getuid getpid getppid])

AC_CHECK_FUNCS_ONCE([getrandom getentropy])

AC_TYPE_SIZE_T
AC_TYPE_SSIZE_T
AC_TYPE_UINTPTR_T

dnl
dnl librhash - first try pkgconfig and then basic search
dnl since the function is defined in rhash.h we need to check for that first,
dnl before we can check for the function, bit crude but seems to work.
dnl

PKG_CHECK_MODULES([LIBRHASH], [librhash], [
  CFLAGS="${CFLAGS} ${LIBRHASH_CFLAGS}"
  LIBS="${LIBS} ${LIBRHASH_LIBS}"
], [
    AC_CHECK_HEADER([rhash.h], [
      AC_CHECK_LIB(rhash, rhash_library_init, [], [
        AC_MSG_ERROR([${LIBRHASH_PKG_ERRORS}. librhash is required.])
      ]) 
    ], [
      AC_MSG_ERROR([${LIBRHASH_PKG_ERRORS}. librhash is required.])
    ])
])

ACX_PTHREAD([], [AC_MSG_ERROR([POSIX threads missing])])

AC_SEARCH_LIBS([log2], [m], [], [AC_MSG_ERROR([unable to find the log2() function])])

CFLAGS="${CFLAGS} ${PTHREAD_CFLAGS}"
CPPFLAGS="${CPPFLAGS} ${PTHREAD_CPPFLAGS}"
LIBS="${LIBS} ${PTHREAD_LIBS}"


AC_DEFUN([IC_CHECK_PATH], [
	  AC_ARG_WITH([$1],
		      AS_HELP_STRING([--with-$1=PATH], [Sets the path to the $1 file]),
		      [],
		      [AS_IF([test "$build" = "$host"],
			     [AC_CHECK_FILE([$4],
					    [with_$2="$4"],
					    [])],
					    [])])
	  AS_IF([test "$with_$2" != "no"],
		[
		 AS_IF([test "$with_$2" = "yes"], [AC_MSG_ERROR([You need to supply a path as value for --with-$1])])
		 AC_DEFINE_UNQUOTED([PATH_$3], ["$with_$2"], [Define to $1 path])
		 ])
])

IC_CHECK_PATH([machine-id], [machine_id], [MACHINE_ID], [/etc/machine-id])
IC_CHECK_PATH([boot-id], [boot_id], [BOOT_ID], [/proc/sys/kernel/random/boot_id])
IC_CHECK_PATH([urandom], [urandom], [URANDOM], [/dev/urandom])


AC_DEFINE(igloo_INTERNAL,1,[Set to signal that we are building libigloo in contrast to linking against libigloo.])

AC_REQUIRE_AUX_FILE([tap-driver.sh])

AC_CONFIG_HEADERS([config.h])

AC_CONFIG_FILES([
  Makefile
  igloo.pc
])

AC_OUTPUT
