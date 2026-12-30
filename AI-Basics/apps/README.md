# 📱 Use your projects on laptop and Android

First install the SDK (Software Development Kit) from [Chapter 4](../04-build-sdk.md) and set its three variables.

## Personal reminder
1. Install the **ntfy** app on Android and subscribe to a long, random topic name. On a laptop, open https://ntfy.sh in a browser, subscribe to the same topic and allow notifications.
2. Run:
```bash
export NTFY_TOPIC="class-replace-with-random-letters"
python remind.py
```
3. Type `drink water in 30 minutes`, check the time, and press `y`.

The public ntfy.sh service lets anyone who knows the topic read it. Never send private, health or work details.

## Phone question box
Run `python phone.py`. On the same Wi-Fi, open `http://LAPTOP-OR-VM-IP:8091`. It has no login, so use it only on a trusted home network and stop it with Ctrl+C.

---
<p align="center"><sub>Prepared by Bhaskar</sub></p>
