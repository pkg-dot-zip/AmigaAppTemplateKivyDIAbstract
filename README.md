# amiga-app-template

This repository is designed to streamline the creation of a new application deployable to the Amiga brain.

For the most up-to-date documentation on using this template repository, please refer to:

[amiga.farm-ng.com - **Developing Custom Applications**](https://amiga.farm-ng.com/docs/brain/brain-apps)

---

This specific repository contains a modified version of the original template that:
- Uses **Dependency Injection** using [Lagom](https://lagom-di.readthedocs.io/en/latest/).
- Contains code to check whether **executing on the Amiga or running locally**.
- Has a shell script to **automatically deploy** the app on the robot from [PyCharm](https://www.jetbrains.com/pycharm/).
- **Abstracts** most code from the original example to make **unit testing easier**.
- Has tasks split into different classes so that it is **easy to add new functionality**.
- **Exports logs** to a folder to read back log output.

This is meant to **speed up development** and **make prototyping a breeze**.

![](https://github.com/farm-ng/amiga-dev-kit/assets/64480560/18dbebd2-98a1-4c5b-b6b4-2c73093fb7df)

---

## How to use the deployment scripts?
### Local (on your machine)
To run your app locally (so on your development machine) you need to execute the already provided `entry.sh` script.
To add this as a configuration you must do the following:
1. Open the project in PyCharm.
2. Click on 'Edit configurations' in the top right.
3. Add a "Shell Script".
4. Select the `entry.sh` file. I recommend naming the configuration "Run Locally".
5. Click on 'Apply'.
![add_shell_script.png](docs/add_shell_script.png)

Now when executing this configuration your project will launch on your local machine.

### Remote (on the Amiga)
> Make sure you are either:
> - On the same network as the Amiga and use its local IP-address.
> - Connected via Tailscale and use its IP-address as noted when running `tailscale status`.

To run your app on the Amiga robot you need to execute the `install_remote.sh` script.
To add this as a configuration you must do the following:
1. Open the project in PyCharm.
2. Click on 'Edit configurations' in the top right.
3. Add a "Shell Script".
4. Select the `install_remote.sh` script.
5. In the 'Script options' field add the following options:

```xml
<SFTP_IP> <SFTP_USER> <DEST_PATH> <SOURCE_FOLDER>
```

For example:
```xml
100.111.xxx.xxx farm-ng-user-xxx /mnt/managed_home/farm-ng-user-xxx/amiga-app-kivy-test /home/user/Documents/CodingProjects/amiga-app-kivy-test
```

6. Click on 'Apply'.

Now when executing this configuration your project will launch on the Amiga robot.