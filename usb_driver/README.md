# USB driver acquisition note

This local directory identifies itself as Android SDK `usb_driver` package revision 13 (`source.properties`). Its INF lists Google as the provider. These local files have not been independently matched to a verified upstream archive.

The binary driver package is intentionally not distributed in this repository. Google's Android SDK license restricts copying and redistribution except where applicable third-party open-source licenses allow it; no separate redistribution license is included with this local package.

To obtain the current Google USB Driver, use Android Studio **SDK Manager → SDK Tools → Google USB Driver**, or the official [Google USB Driver instructions and download](https://developer.android.com/studio/run/win-usb). Google documents this driver for Google devices and says Windows drivers for other devices come from their manufacturer. For the OnePlus 10R, use the appropriate OnePlus/OEM driver if Windows requires one; do not assume this Google package is the exact OnePlus driver.

References:

- [Google USB Driver instructions](https://developer.android.com/studio/run/win-usb)
- [Android SDK license terms](https://developer.android.com/studio/terms)
