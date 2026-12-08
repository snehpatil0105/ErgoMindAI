import winreg


class InstalledAppDetector:

    REGISTRY_PATHS = [

        r"SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall",

        r"SOFTWARE\WOW6432Node\Microsoft\Windows\CurrentVersion\Uninstall"
    ]

    @classmethod
    def get_installed_apps(cls):

        apps = set()

        for path in cls.REGISTRY_PATHS:

            try:

                registry_key = winreg.OpenKey(
                    winreg.HKEY_LOCAL_MACHINE,
                    path
                )

                for i in range(
                    winreg.QueryInfoKey(registry_key)[0]
                ):

                    try:

                        subkey_name = winreg.EnumKey(
                            registry_key,
                            i
                        )

                        subkey = winreg.OpenKey(
                            registry_key,
                            subkey_name
                        )

                        app_name, _ = winreg.QueryValueEx(
                            subkey,
                            "DisplayName"
                        )

                        if app_name:

                            apps.add(app_name)

                    except OSError:
                        pass

            except OSError:
                pass

        return sorted(apps)